#!/usr/bin/env python3
"""Simple Falco alert triage helper.

This script reads Falco-style JSON alerts, extracts useful security context,
maps alerts to MITRE ATT&CK where possible, and prints a concise triage summary.
It is intentionally lightweight so the workflow is easy to review in a portfolio.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


# Step 1: Locate the included example alerts and the default report folder.
DEFAULT_ALERT_DIR = Path(__file__).resolve().parent / "sample-alerts"
REPORT_DIR = Path(__file__).resolve().parent / "reports"

# Keep short descriptions of the candidate threat techniques available to the reviewer.
TECHNIQUE_DETAILS = {
    "T1059": {
        "name": "Command and Scripting Interpreter",
        "description": "Adversaries may abuse command-line shells to execute commands.",
    },
    "T1037": {
        "name": "Boot or Logon Initialization Scripts",
        "description": "Adversaries may modify startup or system configuration paths for persistence.",
    },
}


# Step 2: Read the alert file and check that required data structures are valid.
def load_alert(path: Path) -> dict[str, Any]:
    """Load one alert JSON file from disk."""
    with path.open("r", encoding="utf-8") as alert_file:
        alert = json.load(alert_file)
    if not isinstance(alert, dict):
        raise ValueError("Alert must be a JSON object.")
    if not isinstance(alert.get("output_fields", {}), dict):
        raise ValueError("output_fields must be a JSON object.")
    if not isinstance(alert.get("tags", []), list):
        raise ValueError("tags must be a JSON array.")
    return alert


def display_value(value: Any, default: str = "Not provided") -> str:
    """Render input metadata as plain, single-line text, never as instructions."""
    if not isinstance(value, (str, int, float)) or isinstance(value, bool):
        return default
    printable = "".join(char if char.isprintable() else " " for char in str(value))
    result = printable.strip()  # Preserve repeated interior spaces in evidence.
    return (result[:512] + " [truncated]" if len(result) > 512 else result) or default


def markdown_text(value: str) -> str:
    """Escape input text so report fields are not interpreted as Markdown."""
    return re.sub(r"([\\`*_{}\[\]()#!|~+.\-])", lambda match: chr(92) + match.group(0), html.escape(value, quote=False))


def markdown_evidence(value: str) -> str:
    """Use a text code fence so rendered evidence retains interior spacing."""
    longest = max((len(run) for run in re.findall(r"`+", value)), default=0)
    fence = "`" * max(3, longest + 1)
    return f"{fence}text\n{value}\n{fence}"


def extract_technique(alert: dict[str, Any]) -> str:
    """Find the first MITRE ATT&CK technique ID in the alert tags."""
    tags = alert.get("tags", [])
    for tag in tags:
        if isinstance(tag, str) and tag.startswith("T") and tag[1:].isdigit():
            return tag
    return "Unknown"


# Step 3: Turn the available evidence into a readable summary. The observed command is text, not an action to execute.
def build_summary(alert: dict[str, Any], technique: str) -> str:
    """Create a short human-readable summary from Falco alert fields."""
    context = alert_context(alert)
    rule = context["rule"]
    priority = context["severity"]
    namespace = context["namespace"]
    pod = context["pod"]
    command = context["command"]

    return (
        f"{priority} alert from rule '{rule}' in pod '{pod}' "
        f"within namespace '{namespace}'. Observed command: {command}. "
        f"Candidate MITRE ATT&CK technique from alert tags: {technique}."
    )


# Step 4: Describe why the alert may need investigation without confirming an incident.
def risk_assessment(alert: dict[str, Any], technique: str) -> str:
    """Explain the risk in plain language for analyst and stakeholder review."""
    priority = display_value(alert.get("priority"), "UNKNOWN").upper()

    if technique == "T1059":
        return (
            f"{priority} alert priority: shell or exec activity inside a container may indicate "
            "hands-on-keyboard access, troubleshooting activity, or unauthorized command execution."
        )
    if technique == "T1037":
        return (
            f"{priority} alert priority: writes under /etc may indicate configuration tampering, "
            "persistence preparation, or an unexpected change to a sensitive system path."
        )
    return (
        f"{priority} alert priority: the alert should be reviewed because the behavior was unusual "
        "or did not include a known MITRE ATT&CK mapping."
    )


def recommended_actions(alert: dict[str, Any], technique: str) -> list[str]:
    """Generate practical response actions based on the mapped technique."""
    rule = display_value(alert.get("rule"), "").lower()

    actions = [
        "Review the affected pod, namespace, container image, and user context.",
        "Validate whether the activity was expected administrative behavior.",
        "Preserve relevant logs and alert details for investigation.",
    ]

    if technique == "T1059" or "shell" in rule or "exec" in rule:
        actions.extend(
            [
                "Identify who initiated the shell or exec session.",
                "Check for follow-on commands, privilege escalation, or lateral movement.",
                "If unauthorized activity is confirmed, escalate containment options to the authorized incident owner.",
            ]
        )
    elif technique == "T1037" or "/etc" in rule:
        actions.extend(
            [
                "Review the file path that was modified and compare it with the expected baseline.",
                "Inspect the container image and deployment configuration for unauthorized changes.",
                "If tampering is confirmed, coordinate recovery from a trusted image with the authorized workload owner.",
            ]
        )
    else:
        actions.append("Escalate to a security analyst if the behavior cannot be explained.")

    return actions


# Step 5: Collect workload and process details, keeping missing information explicit.
def alert_context(alert: dict[str, Any]) -> dict[str, str]:
    """Normalize common Falco fields so reports stay easy to build."""
    output_fields = alert.get("output_fields", {})
    return {
        "rule": display_value(alert.get("rule"), "Unknown"),
        "severity": display_value(alert.get("priority"), "UNKNOWN"),
        "namespace": display_value(output_fields.get("k8s.ns.name")),
        "pod": display_value(output_fields.get("k8s.pod.name")),
        "command": display_value(output_fields.get("proc.cmdline")),
        "alert_id": display_value(alert.get("uuid")),
        "time": display_value(alert.get("time")),
        "source": display_value(alert.get("source")),
        "container": display_value(output_fields.get("container.name")),
        "image_repository": display_value(output_fields.get("container.image.repository")),
        "image_tag": display_value(output_fields.get("container.image.tag")),
        "user": display_value(output_fields.get("user.name")),
        "parent": display_value(output_fields.get("proc.pname")),
        "file_path": display_value(output_fields.get("fd.name")),
    }


# Step 6: Bring the source alert, context, candidate mapping and analyst recommendations together.
def analyze_alert(path: Path) -> dict[str, Any]:
    """Load one alert and calculate all derived triage fields."""
    alert = load_alert(path)
    technique = extract_technique(alert)
    details = TECHNIQUE_DETAILS.get(
        technique,
        {
            "name": "Unverified technique",
            "description": "No known local mapping; an analyst must validate the alert tag.",
        },
    )

    return {
        "path": path,
        "alert": alert,
        "context": alert_context(alert),
        "technique": technique,
        "technique_details": details,
        "summary": build_summary(alert, technique),
        "risk": risk_assessment(alert, technique),
        "actions": recommended_actions(alert, technique),
    }


# Step 7: Prepare the results for viewing in the terminal.
def triage_output(analysis: dict[str, Any]) -> str:
    """Build the console triage output for one alert."""
    path = analysis["path"]
    context = analysis["context"]
    technique = analysis["technique"]
    details = analysis["technique_details"]

    lines = [
        f"## Alert Triage: {path.name}",
        "",
        f"- Rule: {context['rule']}",
        f"- Severity: {context['severity']}",
        f"- MITRE ATT&CK: {technique} - {details['name']}",
        f"- Technique Context: {details['description']}",
        f"- Alert ID: {context['alert_id']}",
        f"- Event time: {context['time']}",
        f"- Workload: {context['namespace']} / {context['pod']}",
        f"- Container: {context['container']}",
        f"- Image: {context['image_repository']} (tag: {context['image_tag']})",
        f"- User / parent process: {context['user']} / {context['parent']}",
        "- Disposition: Pending human review; alert alone does not prove compromise.",
        "",
        "### Summary",
        "",
        analysis["summary"],
        "",
        "### Recommended Actions",
        "",
    ]

    for action in analysis["actions"]:
        lines.append(f"- {action}")

    lines.append("")
    return "\n".join(lines)


# Step 8: Prepare a draft report that a human analyst can review.
def report_markdown(analysis: dict[str, Any]) -> str:
    """Create a Markdown incident report with the required report sections."""
    context = analysis["context"]
    technique = analysis["technique"]
    details = analysis["technique_details"]

    lines = [
        "# Incident Report",
        "",
        "## Incident Summary",
        "",
        markdown_text(analysis["summary"]),
        "",
        "## Severity",
        "",
        markdown_text(context["severity"]) + " (source alert priority; not a confirmed incident severity)",
        "",
        "## MITRE ATT&CK Technique",
        "",
        f"{technique} - {details['name']} (candidate mapping from the alert)",
        "",
        "## Detection Rule",
        "",
        markdown_text(context["rule"]),
        "",
        "## Namespace",
        "",
        markdown_text(context["namespace"]),
        "",
        "## Pod",
        "",
        markdown_text(context["pod"]),
        "",
        "## Command Observed",
        "",
        markdown_evidence(context["command"]),
        "",
        "## Evidence Context",
        "",
        f"- Alert ID: {markdown_text(context['alert_id'])}",
        f"- Event time: {markdown_text(context['time'])}",
        f"- Source: {markdown_text(context['source'])}",
        f"- Container: {markdown_text(context['container'])}",
        f"- Image repository: {markdown_text(context['image_repository'])}",
        f"- Image tag: {markdown_text(context['image_tag'])}",
        f"- Reported process user: {markdown_text(context['user'])}",
        f"- Parent process: {markdown_text(context['parent'])}",
        f"- Observed file path: {markdown_text(context['file_path'])}",
        "",
        "## Risk Assessment",
        "",
        markdown_text(analysis["risk"]),
        "",
        "## Evidence Gaps and Disposition",
        "",
        "- Disposition: Pending analyst review; this record alone does not establish compromise.",
        "- Confirm the activity owner and whether a change or maintenance window explains it.",
        "- Correlate independent telemetry and document unavailable evidence; do not infer missing facts.",
        "- No containment, restart, or deployment has been performed by this script.",
        "",
        "## Recommended Actions",
        "",
    ]

    for action in analysis["actions"]:
        lines.append(f"- {action}")

    lines.append("")
    return "\n".join(lines)


# Step 9: Save the report with a unique timestamp, when requested.
def write_report(analysis: dict[str, Any], report_dir: Path | None = None) -> Path:
    """Write one report file using a timestamped incident filename."""
    directory = REPORT_DIR if report_dir is None else report_dir
    directory.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")

    # Microseconds keep filenames unique during multi-alert runs.
    report_path = directory / f"incident-{timestamp}.md"
    report_path.write_text(report_markdown(analysis), encoding="utf-8")
    return report_path


def alert_paths_from_args(args: list[str]) -> list[Path]:
    """Use provided alert paths, or default to every JSON file in sample-alerts."""
    if args:
        return [Path(arg) for arg in args]
    return sorted(DEFAULT_ALERT_DIR.glob("*.json"))


# Step 10: Read the reviewer's options, including whether to create a report.
def main() -> int:
    """Entry point for command-line usage."""
    parser = argparse.ArgumentParser(description="Review local Falco-style JSON alerts without cloud access.")
    parser.add_argument("alerts", nargs="*", help="Alert JSON files (defaults to included examples)")
    parser.add_argument("--report-dir", type=Path, help="Directory for generated Markdown reports")
    parser.add_argument("--no-report", action="store_true", help="Print analysis only; do not write reports")
    args = parser.parse_args()
    if args.no_report and args.report_dir is not None:
        parser.error("--no-report and --report-dir cannot be combined")
    alert_paths = alert_paths_from_args(args.alerts)

    if not alert_paths:
        print("No alert JSON files found.", file=sys.stderr)
        return 1

    # Review each selected alert locally; report input errors instead of continuing silently.
    for path in alert_paths:
        if not path.exists():
            print(f"Alert file not found: {path}", file=sys.stderr)
            return 1
        try:
            analysis = analyze_alert(path)
            report_path = None if args.no_report else write_report(analysis, args.report_dir)
        except (OSError, ValueError) as exc:
            print(f"Unable to process {path.name}: {exc}", file=sys.stderr)
            return 1
        print(triage_output(analysis))
        if report_path is not None:
            print(f"Generated report: {report_path}")
        print()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
