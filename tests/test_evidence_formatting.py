"""Offline regression tests using inert synthetic alert text; nothing is executed."""
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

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


if __name__ == "__main__":
    unittest.main()
