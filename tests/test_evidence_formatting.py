"""Offline regression tests using inert synthetic alert text; nothing is executed."""
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "ai-triage" / "triage.py"
SPEC = importlib.util.spec_from_file_location("triage", CLI)
TRIAGE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(TRIAGE)


class EvidenceFormattingTests(unittest.TestCase):
    # Step 1: Make isolated test records without real telemetry or credentials.
    def alert(self, data, folder):
        path = Path(folder) / "synthetic.json"
        path.write_text(json.dumps(data), encoding="utf-8")
        return path

    # Step 2: Keep literal spaces and prevent report formatting injection.
    def test_preserves_interior_spaces_in_observed_evidence(self):
        observed = 'example "a  b"'
        with tempfile.TemporaryDirectory() as folder:
            path = self.alert({"rule": "Example activity", "output_fields": {"proc.cmdline": observed}}, folder)
            analysis = TRIAGE.analyze_alert(path)
            self.assertEqual(analysis["context"]["command"], observed)
            self.assertIn(observed, TRIAGE.triage_output(analysis))
            report = TRIAGE.report_markdown(analysis)
            self.assertIn("```text\n" + observed + "\n```", report)
            self.assertNotIn(observed, report.split("## Command Observed")[0])

    def test_markdown_sensitive_punctuation_remains_literal(self):
        cases = {"---": r"\-\-\-", "+ observed activity": r"\+ observed activity", "1. observed command": r"1\. observed command"}
        for value, expected in cases.items():
            with self.subTest(value=value):
                self.assertEqual(TRIAGE.markdown_text(value), expected)

    def test_command_containing_backticks_retains_text_fence(self):
        value = "synthetic ``` sample"
        self.assertEqual(TRIAGE.markdown_evidence(value), "````text\nsynthetic ``` sample\n````")

    def test_control_characters_do_not_reach_console(self):
        value = "sample\x1b[31m\nend\u202e"
        result = TRIAGE.display_value(value)
        self.assertNotIn("\x1b", result)
        self.assertNotIn("\n", result)
        self.assertNotIn("\u202e", result)
        self.assertIn(r"\u001b", result)

    # Step 3: Check that matching uses full source evidence, not the shortened display.
    def test_long_rule_preserves_review_focus(self):
        raw = "x" * 900 + " container shell activity"
        with tempfile.TemporaryDirectory() as folder:
            record = TRIAGE.analyze_alert(self.alert({"rule": raw}, folder))
            self.assertTrue(record["context"]["rule"].endswith("[truncated]"))
            self.assertIn("shell", record["focus"])
            self.assertEqual(record["technique"], "Unknown")

    def test_multiple_source_tags_keep_order_and_do_not_invent(self):
        tags = ["T1609", "T1059.003", "T1609", "T1003", "T3", "T99999", "T1003x"]
        with tempfile.TemporaryDirectory() as folder:
            record = TRIAGE.analyze_alert(self.alert({"tags": tags}, folder))
            self.assertEqual(record["techniques"], ("T1609", "T1059.003", "T1003"))
            self.assertIn("credential", record["focus"])
            self.assertIn("shell", record["focus"])
            self.assertIn("Unverified sub-technique", TRIAGE.report_markdown(record))

    def test_credential_context_not_proof_of_theft(self):
        record = TRIAGE.analyze_alert(ROOT / "evaluation/fixtures/credential-alert-context.json")
        self.assertEqual(record["techniques"], ("T1003",))
        self.assertEqual(record["context"]["command"], "Not provided")
        self.assertIn("credential", record["focus"])
        report = TRIAGE.report_markdown(record)
        self.assertIn("No compromise is established", record["risk"])
        self.assertIn("does not establish compromise", report)

    def test_inconsistent_rule_and_source_tags_marked(self):
        with tempfile.TemporaryDirectory() as folder:
            record = TRIAGE.analyze_alert(self.alert({"rule": "container shell", "tags": ["T1003"]}, folder))
            self.assertTrue(any("different review areas" in n for n in record["mapping_notes"]))

    # Step 4: Validate provenance, time and input errors.
    def test_sha256_and_classification_match_original_bytes(self):
        with tempfile.TemporaryDirectory() as folder:
            path = self.alert({"rule": "Example activity"}, folder)
            record = TRIAGE.analyze_alert(path)
            self.assertEqual(record["sha256"], hashlib.sha256(path.read_bytes()).hexdigest())
            self.assertNotIn("CAT 0: Training and Exercises", TRIAGE.report_markdown(record))
            self.assertIn("CAT 0: Training and Exercises", TRIAGE.report_markdown(TRIAGE.analyze_alert(path, lab=True)))

    def test_explicit_timezones_only(self):
        self.assertIn("2026-06-17 05:10:22 HST", TRIAGE.readable_event_time("2026-06-17T15:10:22Z"))
        self.assertIn("lacks timezone", TRIAGE.readable_event_time("2026-06-17T15:10:22"))
        self.assertIn("requires validation", TRIAGE.readable_event_time("bad time"))

    def test_reject_duplicate_keys_and_nonfinite(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "ambiguous.json"
            for raw in ('{"rule":"a","rule":"b"}', '{"priority":NaN}', '{"priority":1e999}'):
                path.write_text(raw, encoding="utf-8")
                with self.assertRaises(ValueError):
                    TRIAGE.analyze_alert(path)

    def test_input_size_is_bounded(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "oversize.json"
            path.write_bytes(b" " * (TRIAGE.MAX_ALERT_BYTES + 1))
            with self.assertRaisesRegex(ValueError, "exceeds"):
                TRIAGE.analyze_alert(path)

    def test_batch_continues_after_bad_input(self):
        with tempfile.TemporaryDirectory() as folder:
            bad = Path(folder) / "bad.json"
            bad.write_text("[]")
            valid = self.alert({"rule": "Example activity"}, folder)
            result = subprocess.run([sys.executable, str(CLI), "--no-report", str(bad), str(valid)],
                                    text=True, capture_output=True, check=False)
            self.assertEqual(result.returncode, 1)
            self.assertIn("synthetic.json", result.stdout)
            self.assertIn("JSON object", result.stderr)

    def test_generated_report_matches_requested_summary_structure(self):
        record = TRIAGE.analyze_alert(ROOT / "ai-triage/sample-alerts/terminal-shell-t1059.json")
        report = TRIAGE.report_markdown(record)
        for heading in ("## Incident Response Summary", "## The 5 Ws", "**Category:**", "**Summary:**",
                        "**What is an incident report?**", "**How to read the results:**",
                        "**Who:**", "**What:**", "**When:**", "**Where:**", "**Why:**"):
            self.assertIn(heading, report)
        self.assertIn("5:10:22 HST", report)
        self.assertIn("CAT 0: Training and Exercises", report)
        self.assertIn("CAT 9: Explained Anomaly", report)
        self.assertIn("Pending analyst review", report)

    # Step 5: Regressions for reviewer findings. Inputs are inert local data.
    def test_non_regular_input_rejected_before_open(self):
        with tempfile.TemporaryDirectory() as folder:
            with patch.object(TRIAGE.os, "open") as opener:
                with self.assertRaisesRegex(ValueError, "regular file"):
                    TRIAGE.analyze_alert(Path(folder))
                opener.assert_not_called()

    def test_all_deduplicated_candidate_tags_preserved_but_display_bounded(self):
        tags = [f"T{2000 + i}" for i in range(TRIAGE.MAX_TECHNIQUES)] + ["T1003", "T1003"]
        with tempfile.TemporaryDirectory() as folder:
            record = TRIAGE.analyze_alert(self.alert({"tags": tags}, folder))
            self.assertEqual(record["techniques"], tuple(dict.fromkeys(tags)))
            self.assertIn("credential", record["focus"])
            for output in (record["summary"], TRIAGE.triage_output(record), TRIAGE.report_markdown(record)):
                self.assertNotIn("T1003", output)
            self.assertTrue(any("additional candidate tags omitted" in note for note in record["mapping_notes"]))

    def test_missing_tags_never_label_unknown_as_a_source_candidate(self):
        with tempfile.TemporaryDirectory() as folder:
            record = TRIAGE.analyze_alert(self.alert({"tags": ["not-a-technique"]}, folder))
            self.assertEqual(record["techniques"], ())
            self.assertNotIn("Unknown (candidate mapping from the alert)", TRIAGE.report_markdown(record))
            self.assertNotIn("(candidate mapping from the alert)", TRIAGE.report_markdown(record))
            self.assertIn("No well-formed ATT&CK technique", TRIAGE.triage_output(record))

    def test_terminal_includes_mapping_conflict_notes(self):
        with tempfile.TemporaryDirectory() as folder:
            record = TRIAGE.analyze_alert(self.alert({"rule": "container shell", "tags": ["T1003"]}, folder))
            for note in record["mapping_notes"]:
                self.assertIn(note, TRIAGE.triage_output(record))

    def test_unlisted_alerts_in_fixture_directories_are_not_training(self):
        # Import the helper from a temporary project so no bundled fixture is changed.
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            script = root / "ai-triage" / "triage.py"
            script.parent.mkdir()
            script.write_bytes(CLI.read_bytes())
            spec = importlib.util.spec_from_file_location("isolated_triage", script)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            for directory in (module.DEFAULT_ALERT_DIR, module.EVALUATION_DIR):
                directory.mkdir(parents=True)
                path = self.alert({"rule": "Example activity"}, directory)
                self.assertFalse(module.analyze_alert(path)["training"])
                self.assertTrue(module.analyze_alert(path, lab=True)["training"])
            known = module.DEFAULT_ALERT_DIR / "terminal-shell-t1059.json"
            known.write_text('{}', encoding="utf-8")
            self.assertFalse(module.analyze_alert(known)["training"])
            bundled = (ROOT / "ai-triage/sample-alerts/terminal-shell-t1059.json").read_bytes()
            lf = bundled.replace(b"\r\n", b"\n")
            for variant in (lf, lf.replace(b"\n", b"\r\n")):
                known.write_bytes(variant)
                self.assertTrue(module.analyze_alert(known)["training"])
            known.write_bytes(lf.replace(b"\n", b"\r\r\n"))
            self.assertFalse(module.analyze_alert(known)["training"])

    def test_conflicting_source_event_times_visible_in_both_outputs(self):
        record = TRIAGE.analyze_alert(ROOT / "ai-triage/sample-alerts/terminal-shell-t1059.json")
        self.assertIn("15:10:22 UTC", record["event_time"])
        for output in (TRIAGE.triage_output(record), TRIAGE.report_markdown(record)):
            self.assertIn("top-level time", output)
            self.assertIn("17:50:22 UTC", output)
            self.assertIn("Conflicting event timestamps", output)

    def test_fractional_precision_in_both_timezones(self):
        for fraction in ("125", "875", "123456789"):
            with self.subTest(fraction=fraction):
                label = TRIAGE.readable_event_time(f"2026-06-17T15:10:22.{fraction}Z")
                self.assertIn(f"15:10:22.{fraction} UTC", label)
                self.assertIn(f"05:10:22.{fraction} HST", label)

    def test_equivalent_timestamps_with_different_precision_do_not_conflict(self):
        # 1970-01-20 00:00:00.125 UTC, represented in epoch nanoseconds and ISO.
        alert = {"time": "1970-01-19T14:00:00.125-10:00", "output_fields": {"evt.time": 1641600125000000}}
        _, notes = TRIAGE.event_time_evidence(alert)
        self.assertTrue(any("same instant" in note for note in notes))
        self.assertFalse(any("Conflicting" in note for note in notes))
        for value, iso, expected in (
            (0, "1970-01-01T00:00:00Z", "same instant"),
            ("+1", "1970-01-01T00:00:00.000000001Z", "same instant"),
            (-1, "1969-12-31T23:59:59.999999999Z", "same instant"),
            (1, "1970-01-01T00:00:00Z", "Conflicting event timestamps"),
            (-1, "1970-01-01T00:00:00Z", "Conflicting event timestamps"),
        ):
            with self.subTest(value=value, iso=iso):
                _, notes = TRIAGE.event_time_evidence({"time": iso, "output_fields": {"evt.time": value}})
                self.assertTrue(any(expected in note for note in notes), notes)
        for value in (True, 1.0, "1.0", "1e3", "0" * 22):
            with self.subTest(value=value):
                _, notes = TRIAGE.event_time_evidence({"output_fields": {"evt.time": value}})
                self.assertTrue(any("not a recognized" in note for note in notes), notes)
        _, notes = TRIAGE.event_time_evidence({"output_fields": {"evt.time": "9" * 21}})
        self.assertTrue(any("could not be normalized" in note for note in notes), notes)

    def test_unverified_alternate_timestamp_does_not_replace_primary(self):
        label, notes = TRIAGE.event_time_evidence({"output_fields": {"evt.time": 1781718622000000000}})
        self.assertEqual(label, "Not provided")
        self.assertTrue(any("not substituted" in note for note in notes))
        _, notes = TRIAGE.event_time_evidence({"output_fields": {"evt.time": "unparsable"}})
        self.assertTrue(any("not a recognized" in note for note in notes))

    def test_literal_backslash_u_text_distinguished_from_inserted_escape(self):
        with tempfile.TemporaryDirectory() as folder:
            literal = TRIAGE.analyze_alert(self.alert({"output_fields": {"proc.cmdline": r"example\u000a"}}, folder))
            control = TRIAGE.analyze_alert(self.alert({"output_fields": {"proc.cmdline": "example\n"}}, folder))
            self.assertEqual(literal["context"]["command"], control["context"]["command"])
            self.assertIn("No control escapes inserted", literal["command_display_note"])
            self.assertIn("7: U+000A", control["command_display_note"])
            self.assertIn("U+000A", TRIAGE.triage_output(control))
            self.assertIn(TRIAGE.markdown_text("U+000A"), TRIAGE.report_markdown(control))

    def test_whitespace_only_command_is_preserved(self):
        with tempfile.TemporaryDirectory() as folder:
            for command in ("   ", " \t "):
                record = TRIAGE.analyze_alert(self.alert({"output_fields": {"proc.cmdline": command}}, folder))
                self.assertNotEqual(record["context"]["command"], "Not provided")
                self.assertEqual(record["context"]["command"], command.replace("\t", r"\u0009"))
            self.assertEqual(TRIAGE.display_value("   "), "Not provided")

    def test_only_configuration_specific_rule_text_matches_configuration(self):
        for rule in ("Write below binary dir", "Unrelated file write"):
            focus, _ = TRIAGE.review_focus({"rule": rule}, ())
            self.assertNotIn("configuration", focus)
            self.assertNotIn("configuration write", TRIAGE.risk_assessment({"rule": rule}, "Unknown"))
        for rule in ("AI Write Under Etc In Container", "Configuration change", "Write under /etc"):
            focus, _ = TRIAGE.review_focus({"rule": rule}, ())
            self.assertIn("configuration", focus)


if __name__ == "__main__":
    unittest.main()
