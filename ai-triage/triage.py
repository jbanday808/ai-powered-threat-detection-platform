#!/usr/bin/env python3
"""Review local Falco-style JSON alerts. No command execution, network, or model calls."""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import math
import os
import re
import stat
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

# Step 1: Set safe input limits and locate bundled training examples.
ROOT = Path(__file__).resolve().parent
DEFAULT_ALERT_DIR = ROOT / "sample-alerts"
EVALUATION_DIR = ROOT.parent / "evaluation" / "fixtures"
REPORT_DIR = ROOT / "reports"
# Explicit allowlist of bundled, unchanged records; accept LF and CRLF checkout bytes.
# A new or replaced record requires the reviewer's deliberate --lab declaration.
BUNDLED_TRAINING_FILES = {
    (DEFAULT_ALERT_DIR / "terminal-shell-t1059.json").resolve(): {
        "3e98123e1a51b17270d6dd765bfd2e1adf07fb344acfb0a61ea4e7ea7f2113a9",
        "95f5fdc7093b8ba8dbe393c94346fbf2170c5a457103b4c21462b7b418dbad66",
    },
    (DEFAULT_ALERT_DIR / "suspicious-exec.json").resolve(): {
        "63a0c7893bed452524292efd7fec2c44ad70863286864e0ab26a60bbea18f139",
        "9e4e3198e57bf351498a7e0986d5e3d28395f4337d093877c6077f99de11485d",
    },
    (DEFAULT_ALERT_DIR / "write-under-etc-t1037.json").resolve(): {
        "891901e34998901ad9b716dc4e9453346d4694774282418b1af54f5513a9eb6b",
        "795fe04f7c61bf41e291f835df711200c528093a0ab30178affe58bbd259b513",
    },
    (EVALUATION_DIR / "expected-maintenance.json").resolve(): {
        "45e0d6c93656ac5ad890a86914211918ae1dcf43a65821fc092e234555378067",
        "c6a6e04b694d08249f3e10e7e446735d326220620c00765f2e8ca12df6f7e461",
    },
    (EVALUATION_DIR / "incomplete-context.json").resolve(): {
        "5be49f378f22bcd3704df5e7d7145e53a0a2909d5f9b3a1cb4efc83e90defbde",
        "08a0a2d8c19aae0a857c7f16ff4150cb8c3cb5396f5ff92c01e37fab6a447609",
    },
    (EVALUATION_DIR / "credential-alert-context.json").resolve(): {
        "9c5bbb07b71b31a151d44584591fa4b8d765a660773ed2d559d14c168863c5a2",
        "1d524d0bfdba65b1835ca8378c31d0a430ec4ad2436bf3c91cf8c9d96ccbd0df",
    },
}
MAX_ALERT_BYTES = 4 * 1024 * 1024
MAX_DISPLAY = 512
MAX_TECHNIQUES = 32
HST = timezone(timedelta(hours=-10), "HST")
CAT_GUIDE = "https://www.jcs.mil/Portals/36/Documents/Library/Manuals/m651001.pdf"
TECHNIQUE_TAG = re.compile(r"T\d{4}(?:\.\d{3})?\Z", re.ASCII)
MARKDOWN_PUNCTUATION = re.compile(r"([\\`*_{}\[\]()#!|~+.\-])")
RULE_SHELL = re.compile(r"\b(?:shell|exec)\b", re.IGNORECASE)
RULE_CONFIG = re.compile(r"\bconfig(?:uration)?\b|/etc(?:/|\b)|\b(?:under|below|within|in)\s+etc\b", re.IGNORECASE)
RULE_CREDENTIAL = re.compile(r"\b(?:shadow|credential|password)\b", re.IGNORECASE)
BACKTICKS = re.compile(r"`+")
ISO_EVENT_TIME = re.compile(
    r"\d{4}-\d{2}-\d{2}[Tt ]\d{2}:\d{2}:\d{2}(?:[.,](\d{1,9}))?(?:Z|[+-]\d{2}:?\d{2})\Z",
    re.ASCII,
)
EPOCH = datetime(1970, 1, 1, tzinfo=timezone.utc)
NANOSECONDS = 1_000_000_000
TECHNIQUE_DETAILS = {
    "T1059": {
        "name": "Command and Scripting Interpreter",
        "description": "Reported interpreter activity needs authorization and context.",
        "focus": "shell",
    },
    "T1037": {
        "name": "Boot or Logon Initialization Scripts",
        "description": "A file write alone does not establish startup or persistence behavior.",
        "focus": "configuration",
    },
    "T1003": {
        "name": "OS Credential Dumping",
        "description": "A credential-related access alert does not establish successful credential theft.",
        "focus": "credential",
    },
    "T1609": {
        "name": "Container Administration Command",
        "description": "Review administrative workload activity against independent audit records.",
        "focus": "shell",
    },
    "T1078": {
        "name": "Valid Accounts",
        "description": "Account misuse requires identity and authorization evidence.",
        "focus": "identity",
    },
}
UNKNOWN_TECHNIQUE = {
    "name": "Unverified technique",
    "description": "No known local mapping; an analyst must validate the alert tag.",
    "focus": "",
}
FIELDS = {
    "namespace": "k8s.ns.name",
    "pod": "k8s.pod.name",
    "container": "container.name",
    "container_id": "container.id",
    "image_repository": "container.image.repository",
    "image_tag": "container.image.tag",
    "user": "user.name",
    "user_uid": "user.uid",
    "process": "proc.name",
    "parent": "proc.pname",
    "file_path": "fd.name",
}
REVIEW_FIELDS = ("alert_id", "time", "namespace", "pod", "container", "image_repository", "user", "parent")

# Step 2: Read each file once, check structure, and retain its exact SHA-256 fingerprint.
def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate JSON key; source alert is ambiguous.")
        result[key] = value
    return result


def _invalid_constant(_: str) -> None:
    raise ValueError("Non-finite JSON number is not supported.")


def _finite_float(value: str) -> float:
    number = float(value)
    if not math.isfinite(number):
        raise ValueError("Non-finite JSON number is not supported.")
    return number


def _read_alert(path: Path) -> tuple[dict[str, Any], str]:
    # Reject non-regular paths before opening. Nonblocking open and a descriptor
    # check also guard against a changed file type between stat and open on POSIX.
    if not stat.S_ISREG(path.stat().st_mode):
        raise ValueError("Alert input must be a regular file.")
    flags = os.O_RDONLY | getattr(os, "O_NONBLOCK", 0) | getattr(os, "O_BINARY", 0)
    descriptor = os.open(path, flags)
    with os.fdopen(descriptor, "rb") as source:
        if not stat.S_ISREG(os.fstat(source.fileno()).st_mode):
            raise ValueError("Alert input must be a regular file.")
        raw = source.read(MAX_ALERT_BYTES + 1)
    if len(raw) > MAX_ALERT_BYTES:
        raise ValueError("Alert exceeds the 4 MiB local-review limit.")
    try:
        alert = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=_unique_object,
                           parse_constant=_invalid_constant, parse_float=_finite_float)
    except RecursionError as error:
        raise ValueError("Alert contains excessively nested JSON.") from error
    if not isinstance(alert, dict):
        raise ValueError("Alert must be a JSON object.")
    if not isinstance(alert.get("output_fields", {}), dict):
        raise ValueError("output_fields must be a JSON object.")
    if not isinstance(alert.get("tags", []), list):
        raise ValueError("tags must be a JSON array.")
    return alert, hashlib.sha256(raw).hexdigest()


def load_alert(path: Path) -> dict[str, Any]:
    """Load and validate one alert, without interpreting its contents as commands."""
    return _read_alert(path)[0]


# Step 3: Keep the full input for matching; bound and escape only the displayed text.
def _scalar(value: Any) -> str | None:
    if isinstance(value, bool) or not isinstance(value, (str, int, float)):
        return None
    if isinstance(value, float) and not math.isfinite(value):
        return None
    return str(value)


def display_value(value: Any, default: str = "Not provided", *, preserve_outer: bool = False) -> str:
    """Render a single line, preserving printable spaces and showing control characters safely."""
    raw = _scalar(value)
    if raw is None:
        return default
    raw = raw if preserve_outer else raw.strip()
    if not raw:
        return default
    # Avoid walking or normalizing the remainder of large inputs for display.
    clipped = raw[:MAX_DISPLAY]
    printable = clipped if clipped.isprintable() else "".join(
        char if char.isprintable() else f"\\u{ord(char):04x}" for char in clipped
    )
    return printable + (" [truncated]" if len(raw) > MAX_DISPLAY else "")


def command_display_note(value: Any) -> str:
    """Make escaped controls distinguishable from genuine backslash-u text."""
    raw = _scalar(value)
    if raw is None or not raw:
        return "No command text supplied."
    positions = [f"{index}: U+{ord(char):04X}"
                 for index, char in enumerate(raw[:MAX_DISPLAY]) if not char.isprintable()]
    if not positions:
        return "No control escapes inserted in the displayed command prefix; any backslash-u text is literal."
    return ("Control escapes inserted at zero-based source character offsets: " + ", ".join(positions)
            + ". Other backslash-u text is literal; preserve the original JSON for exact evidence.")


def markdown_text(value: str) -> str:
    """Prevent input from turning into Markdown formatting, links, or HTML."""
    return MARKDOWN_PUNCTUATION.sub(lambda match: "\\" + match.group(0), html.escape(value, quote=False))


def markdown_evidence(value: str) -> str:
    """Fence literal evidence separately, keeping spaces and backticks visible."""
    longest = max((len(run) for run in BACKTICKS.findall(value)), default=0)
    fence = "`" * max(3, longest + 1)
    return f"{fence}text\n{value}\n{fence}"


# Step 4: Recognize source-provided technique IDs and review-focused context.
def extract_techniques(alert: dict[str, Any]) -> tuple[str, ...]:
    """Return unique, well-formed source tags in their original order; never invent a tag."""
    return tuple(dict.fromkeys(tag for tag in alert.get("tags", [])
                               if isinstance(tag, str) and TECHNIQUE_TAG.fullmatch(tag)))


def extract_technique(alert: dict[str, Any]) -> str:
    """Keep the first source tag available for older review callers."""
    return next(iter(extract_techniques(alert)), "Unknown")


def technique_details(tag: str) -> dict[str, str]:
    if tag in TECHNIQUE_DETAILS:
        return TECHNIQUE_DETAILS[tag]
    if "." in tag and tag.split(".", 1)[0] in TECHNIQUE_DETAILS:
        parent = TECHNIQUE_DETAILS[tag.split(".", 1)[0]]
        return {
            "name": "Unverified sub-technique",
            "description": f"Parent family: {parent['name']}; validate the exact sub-technique.",
            "focus": parent["focus"],
        }
    return UNKNOWN_TECHNIQUE


def review_focus(alert: dict[str, Any], techniques: tuple[str, ...]) -> tuple[list[str], list[str]]:
    """Use complete rule text and source tags for review suggestions, never final attribution."""
    rule = _scalar(alert.get("rule")) or ""
    tag_focus = {technique_details(tag)["focus"] for tag in techniques} - {""}
    rule_focus: set[str] = set()
    # More specific file or credential rules take precedence over a generic shell term.
    if RULE_CREDENTIAL.search(rule):
        rule_focus.add("credential")
    elif RULE_CONFIG.search(rule):
        rule_focus.add("configuration")
    elif RULE_SHELL.search(rule):
        rule_focus.add("shell")
    focuses = tag_focus | rule_focus
    notes = []
    if rule_focus and tag_focus and rule_focus.isdisjoint(tag_focus):
        notes.append("Rule wording and mapped tags point to different review areas; validate the mapping.")
    if not techniques:
        notes.append("No well-formed ATT&CK technique was supplied in the source tags.")
    if any(technique_details(tag)["name"].startswith("Unverified") for tag in techniques):
        notes.append("One or more source tags need analyst verification.")
    if rule_focus == {"shell"} and "T1609" not in techniques:
        notes.append("Container administration context (T1609) may be relevant only if independently corroborated; not assigned.")
    return sorted(focuses), notes


# Step 5: Extract workload metadata once and flag missing evidence.
def alert_context(alert: dict[str, Any]) -> dict[str, str]:
    fields = alert.get("output_fields", {})
    return {
        "rule": display_value(alert.get("rule"), "Unknown"),
        "severity": display_value(alert.get("priority"), "UNKNOWN"),
        "alert_id": display_value(alert.get("uuid")),
        "time": display_value(alert.get("time")),
        "source": display_value(alert.get("source")),
        "command": display_value(fields.get("proc.cmdline"), preserve_outer=True),
        **{name: display_value(fields.get(key)) for name, key in FIELDS.items()},
    }


def _format_event_time(seconds: int, fraction: str) -> str:
    utc = EPOCH + timedelta(seconds=seconds)
    hst = utc.astimezone(HST)
    suffix = "." + fraction if fraction else ""
    return f"{utc:%Y-%m-%d %H:%M:%S}{suffix} UTC ({hst:%Y-%m-%d %H:%M:%S}{suffix} HST)"


def _parse_iso_time(raw: str | None) -> tuple[str, int | None]:
    """Preserve source precision through nanoseconds, avoiding float conversion."""
    if raw is None:
        return "Not provided", None
    if len(raw) > 64:
        return "Not established (source timestamp requires validation)", None
    try:
        stamp = datetime.fromisoformat(raw)
        if stamp.tzinfo is None or stamp.utcoffset() is None:
            return "Not established (source timestamp lacks timezone)", None
        match = ISO_EVENT_TIME.fullmatch(raw)
        if match is None:
            raise ValueError("Unrecognized timestamp format or precision")
        frac = match.group(1) or ""
        delta = stamp.astimezone(timezone.utc).replace(microsecond=0) - EPOCH
        seconds = delta.days * 86400 + delta.seconds
        ns = seconds * NANOSECONDS + int(frac.ljust(9, "0"))
        return _format_event_time(seconds, frac), ns
    except (ValueError, OverflowError):
        return "Not established (source timestamp requires validation)", None


def readable_event_time(raw: str | None) -> str:
    """Show UTC and Hawaii time for an explicit, timezone-aware source timestamp."""
    return _parse_iso_time(raw)[0]


def event_time_evidence(alert: dict[str, Any]) -> tuple[str, list[str]]:
    """Compare top-level time and Falco epoch-nanosecond event time without guessing."""
    primary, primary_ns = _parse_iso_time(_scalar(alert.get("time")))
    fields = alert.get("output_fields", {})
    notes: list[str] = []
    if "evt.time" not in fields:
        return primary, notes
    raw = fields["evt.time"]
    value = _scalar(raw)
    # The field contract supplies nanoseconds; do not infer units from digit count.
    # Accept signed integers within a bounded length, rejecting floats and time strings.
    if value is None or not re.fullmatch(r"[+-]?[0-9]{1,21}", value, re.ASCII):
        notes.append("output_fields.evt.time is present but not a recognized integer epoch-nanosecond timestamp; validate the source.")
        return primary, notes
    try:
        ns = int(value)
        seconds, fraction = divmod(ns, NANOSECONDS)
        alternate = _format_event_time(seconds, f"{fraction:09d}" if fraction else "")
    except (ValueError, OverflowError):
        notes.append("output_fields.evt.time could not be normalized; validate the source.")
        return primary, notes
    notes.append(f"output_fields.evt.time (epoch nanoseconds): {alternate}.")
    if primary_ns is None:
        notes.append("Top-level time is unverified; the alternate timestamp is recorded separately, not substituted.")
    elif primary_ns != ns:
        notes.append("Conflicting event timestamps: top-level time and output_fields.evt.time disagree; validate the timeline before relying on either.")
    else:
        notes.append("Top-level time and output_fields.evt.time represent the same instant; independent corroboration is still required.")
    return primary, notes


def build_summary(alert: dict[str, Any], technique: str, context: dict[str, str] | None = None,
                  techniques: tuple[str, ...] = ()) -> str:
    """Describe the source, with literal command evidence kept in its separate field."""
    ctx = alert_context(alert) if context is None else context
    tags = techniques[:MAX_TECHNIQUES] or extract_techniques(alert)[:MAX_TECHNIQUES]
    mapping = (f"Candidate MITRE ATT&CK technique(s) from alert tags: {', '.join(tags)}. "
               if tags else "No well-formed candidate MITRE ATT&CK technique was supplied. ")
    return (
        f"{ctx['severity']} alert from rule '{ctx['rule']}' in pod '{ctx['pod']}' "
        f"within namespace '{ctx['namespace']}'. See Command Observed for the recorded text. "
        + mapping +
        "Unauthorized activity has not been confirmed."
    )


def risk_assessment(alert: dict[str, Any], technique: str,
                    focus: list[str] | None = None) -> str:
    """Describe potential review needs without calculating a false risk score."""
    priority = display_value(alert.get("priority"), "UNKNOWN")
    areas = review_focus(alert, (technique,) if technique != "Unknown" else ())[0] if focus is None else focus
    descriptions = {
        "shell": "shell or exec activity may be expected troubleshooting or unauthorized activity",
        "configuration": "a reported configuration write may need maintenance or baseline validation",
        "credential": "credential-related activity needs authorization and access review",
        "identity": "account activity requires independent identity and authorization evidence",
    }
    reasons = [descriptions[area] for area in areas]
    return f"{priority} alert priority: " + ("; ".join(reasons) if reasons else
        "the observed behavior requires further review") + ". No compromise is established by this alert."


def recommended_actions(alert: dict[str, Any], technique: str,
                        focus: list[str] | None = None) -> list[str]:
    """Suggest read-only investigation and human approval; never execute a response."""
    areas = review_focus(alert, (technique,) if technique != "Unknown" else ())[0] if focus is None else focus
    actions = [
        "Review the affected pod, namespace, container image, and user context.",
        "Validate whether the activity was expected administrative behavior.",
        "Preserve relevant logs and alert details for investigation.",
    ]
    if "shell" in areas:
        actions.append("Identify the initiating identity using approved audit and activity records.")
    if "configuration" in areas:
        actions.append("Compare the reported change with approved deployment records and the expected baseline.")
    if "credential" in areas:
        actions.append("Review whether access was authorized and whether independent evidence establishes exposure.")
    if "identity" in areas:
        actions.append("Corroborate the account identity, authorization and related authentication records.")
    if not areas:
        actions.append("Escalate to a security analyst if the behavior cannot be explained.")
    actions.append("If unauthorized activity is confirmed, refer response options to the authorized incident owner.")
    return actions


# Step 6: Analyze one record, preserving provenance and separating factual gaps from conclusions.
def analyze_alert(path: Path, *, lab: bool = False) -> dict[str, Any]:
    alert, sha256 = _read_alert(path)
    context = alert_context(alert)
    techniques = extract_techniques(alert)
    primary = next(iter(techniques), "Unknown")
    focus, notes = review_focus(alert, techniques)
    if len(techniques) > MAX_TECHNIQUES:
        notes.append(f"{len(techniques) - MAX_TECHNIQUES} additional candidate tags omitted from display; review the original JSON.")
    time_label, time_notes = event_time_evidence(alert)
    missing = [field for field in REVIEW_FIELDS if context[field] == "Not provided"]
    if time_label.startswith("Not established") and "time" not in missing:
        missing.append("time (unverified)")
    if any(note.startswith("Conflicting event timestamps:") for note in time_notes):
        missing.append("time (conflicting source timestamps)")
    # Only known bundled examples or an explicit reviewer declaration are classified as training.
    training = lab or sha256 in BUNDLED_TRAINING_FILES.get(path.resolve(), ())
    return {
        "path": path, "alert": alert, "context": context, "technique": primary,
        "techniques": techniques, "technique_details": technique_details(primary),
        "summary": build_summary(alert, primary, context, techniques[:MAX_TECHNIQUES]),
        "risk": risk_assessment(alert, primary, focus),
        "actions": recommended_actions(alert, primary, focus),
        "focus": focus, "mapping_notes": notes, "missing": missing,
        "sha256": sha256, "event_time": time_label, "time_notes": time_notes, "training": training,
        "command_display_note": command_display_note(alert.get("output_fields", {}).get("proc.cmdline")),
    }


# Step 7: Present concise terminal output; keep hostile/long input bounded as data.
def triage_output(analysis: dict[str, Any]) -> str:
    ctx = analysis["context"]
    tags = analysis["techniques"][:MAX_TECHNIQUES]
    lines = [
        f"## Alert Triage: {display_value(analysis['path'].name)}", "",
        f"- Rule: {ctx['rule']}", f"- Severity: {ctx['severity']} (source priority)",
        "- MITRE ATT&CK: " + (", ".join(f"{tag} - {technique_details(tag)['name']}" for tag in tags)
                              or "Unknown (no well-formed source tags)"),
        *(f"- Mapping note: {note}" for note in analysis["mapping_notes"]),
        f"- Alert ID: {ctx['alert_id']}", f"- Event time (top-level time): {analysis['event_time']}",
        *(f"- Time evidence: {note}" for note in analysis["time_notes"]),
        f"- Workload: {ctx['namespace']} / {ctx['pod']}",
        f"- Container: {ctx['container']}",
        f"- Image: {ctx['image_repository']} (tag: {ctx['image_tag']})",
        f"- User / parent process: {ctx['user']} / {ctx['parent']}",
        f"- Command observed (text only): {ctx['command']}",
        f"- Command display: {analysis['command_display_note']}",
        f"- Source SHA-256: {analysis['sha256']}",
        "- Missing review fields: " + (", ".join(analysis["missing"]) or "None of the listed fields"),
        "- Disposition: Pending human review; alert alone does not prove compromise.", "",
        "### Summary", "", analysis["summary"], "", "### Recommended Actions", "",
        *(f"- {action}" for action in analysis["actions"]), "",
    ]
    return "\n".join(lines)


# Step 8: Create the requested IR summary and 5 Ws; classification remains human-reviewed.
def report_markdown(analysis: dict[str, Any]) -> str:
    ctx = analysis["context"]
    esc = markdown_text
    category = f"Container runtime security, {esc(ctx['severity'])} source alert priority. "
    if analysis["training"]:
        category += f"[CAT 0: Training and Exercises]({CAT_GUIDE}#page=51) applies to this training review. "
    else:
        category += "Incident category not assigned; analyst verification required. "
    category += (f"[CAT 9: Explained Anomaly (Event)]({CAT_GUIDE}#page=53) is illustrative only if further "
                 "investigation establishes non-malicious activity and no other category applies.")
    tags = analysis["techniques"][:MAX_TECHNIQUES]
    tag_text = ", ".join(tags) or "None supplied"
    lines = [
        "# Incident Report", "", "**Analyst:** Cyber Threat Hunter | Draft for human review", "",
        "## Incident Response Summary", "",
        f"**Category:** {category}", "",
        f"**Summary:** Event time (top-level time): {esc(analysis['event_time'])}. {esc(analysis['summary'])}", "",
        "**What is an incident report?** A written record of a security investigation and its findings.", "",
        "**How to read the results:** The source alert and generated report describe the same evidence. "
        "Neither proves compromise without additional validation.", "",
        "## The 5 Ws", "",
        f"- **Who:** Cyber Threat Hunter; reported process user: {esc(ctx['user'])}. Initiating identity is not verified.",
        f"- **What:** {esc(ctx['rule'])}; source-provided candidate technique(s): {tag_text}.",
        f"- **When:** {esc(analysis['event_time'])} (top-level time).",
        *(f"  - {esc(note)}" for note in analysis["time_notes"]),
        f"- **Where:** Namespace {esc(ctx['namespace'])}; pod {esc(ctx['pod'])}; container {esc(ctx['container'])}.",
        "- **Why:** Determine whether reported activity was authorized or requires investigation.", "",
        "## Evidence and limitations", "",
        "| Check | Verified finding | Limitation |",
        "|---|---|---|",
        f"| Source alert | {esc(ctx['rule'])}; {esc(ctx['severity'])} source priority | Alert alone does not confirm an incident. |",
        f"| Workload | {esc(ctx['namespace'])} / {esc(ctx['pod'])} | Workload ownership and activity authorization require verification. |",
        f"| Time | {esc(analysis['event_time'])} (top-level time) | Source time is not an independently corroborated incident timeline; review time evidence above. |",
        f"| Candidate mapping | {tag_text} | Tags describe candidate techniques; adversary behavior is unconfirmed. |",
        "| Provenance | Source file SHA-256 recorded below | A fingerprint verifies file identity, not authenticity or impact. |",
        "| Response | Local draft prepared | No containment, restart, or deployment has been performed. |", "",
        "## Severity", "", esc(ctx["severity"]) + " (source alert priority; not a confirmed incident severity)", "",
        "## MITRE ATT&CK Technique", "",
        *(f"- {tag} - {technique_details(tag)['name']} (candidate mapping from the alert)" for tag in tags),
        *(f"- {esc(note)}" for note in analysis["mapping_notes"]), "",
        "## Detection Rule", "", esc(ctx["rule"]), "",
        "## Namespace", "", esc(ctx["namespace"]), "",
        "## Pod", "", esc(ctx["pod"]), "",
        "## Command Observed", "", markdown_evidence(ctx["command"]), "",
        f"**Command display:** {esc(analysis['command_display_note'])}", "",
        "## Evidence Context", "",
        f"- Source SHA-256: `{analysis['sha256']}`",
        f"- Alert ID: {esc(ctx['alert_id'])}",
        f"- Event time (source): {esc(ctx['time'])}",
        f"- Source: {esc(ctx['source'])}",
        f"- Container: {esc(ctx['container'])}",
        f"- Container ID: {esc(ctx['container_id'])}",
        f"- Image repository: {esc(ctx['image_repository'])}",
        f"- Image tag: {esc(ctx['image_tag'])}",
        f"- Reported process user: {esc(ctx['user'])}",
        f"- Reported process UID: {esc(ctx['user_uid'])}",
        f"- Process: {esc(ctx['process'])}",
        f"- Parent process: {esc(ctx['parent'])}",
        f"- Observed file path: {esc(ctx['file_path'])}", "",
        "## Risk Assessment", "", esc(analysis["risk"]), "",
        "## Evidence Gaps and Disposition", "",
        "- Disposition: Pending analyst review; this record alone does not establish compromise.",
        "- Missing review fields: " + (", ".join(analysis["missing"]) or "None of the listed fields; authorization still unverified."),
        "- Confirm the activity owner and whether a change or maintenance window explains it.",
        "- Correlate independent telemetry and document unavailable evidence; do not infer missing facts.",
        "- No containment, restart, or deployment has been performed by this script.",
        "- Display fields are bounded and non-printable characters are shown as escapes; preserve the original JSON for exact evidence.",
        "",
        "**Disposition:** Inconclusive; pending analyst review. CAT 9 is not assigned.", "",
        "**Next action:** Validate the activity owner and independent evidence before escalating any response.", "",
        "**Handoff:** Training or authorized review draft; observed alert context recorded. Authorization and impact remain unverified.", "",
        "## Recommended Actions", "", *(f"- {action}" for action in analysis["actions"]), "",
    ]
    return "\n".join(lines)


# Step 9: Save a fresh report without overwriting an existing evidence file.
def write_report(analysis: dict[str, Any], report_dir: Path | None = None) -> Path:
    directory = REPORT_DIR if report_dir is None else report_dir
    directory.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    rendered = report_markdown(analysis)
    for attempt in range(100):
        suffix = "" if attempt == 0 else f"-{attempt}"
        report_path = directory / f"incident-{timestamp}{suffix}.md"
        try:
            with report_path.open("x", encoding="utf-8") as handle:
                handle.write(rendered)
            return report_path
        except FileExistsError:
            continue
    raise OSError("Could not allocate a unique report name.")


def alert_paths_from_args(args: list[str]) -> list[Path]:
    return [Path(arg) for arg in args] if args else sorted(DEFAULT_ALERT_DIR.glob("*.json"))


# Step 10: Process the selected local alerts independently; report errors and continue the batch.
def main() -> int:
    parser = argparse.ArgumentParser(description="Review local Falco-style JSON alerts without cloud access.")
    parser.add_argument("alerts", nargs="*", help="Alert JSON files (defaults to included examples)")
    parser.add_argument("--report-dir", type=Path, help="Directory for generated Markdown reports")
    parser.add_argument("--no-report", action="store_true", help="Print analysis only; do not write reports")
    parser.add_argument("--lab", action="store_true", help="Explicitly designate input as authorized training data")
    args = parser.parse_args()
    if args.no_report and args.report_dir is not None:
        parser.error("--no-report and --report-dir cannot be combined")
    paths = alert_paths_from_args(args.alerts)
    if not paths:
        print("No alert JSON files found.", file=sys.stderr)
        return 1
    failures = 0
    for path in paths:
        try:
            analysis = analyze_alert(path, lab=args.lab)
            report_path = None if args.no_report else write_report(analysis, args.report_dir)
        except (OSError, ValueError) as exc:
            failures += 1
            print(f"Unable to process {display_value(path.name)}: {display_value(str(exc))}", file=sys.stderr)
            continue
        print(triage_output(analysis))
        if report_path is not None:
            print(f"Generated report: {display_value(str(report_path))}")
        print()
    if failures:
        print(f"Review completed with {failures} input or report error(s).", file=sys.stderr)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
