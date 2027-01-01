"""Offline, standard-library checks of the reviewer entry point."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


# Step 1: Locate the local triage command and example alert.
ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "ai-triage" / "triage.py"
SAMPLE = ROOT / "ai-triage" / "sample-alerts" / "terminal-shell-t1059.json"


# Step 2: Run the reviewer checks with local examples and temporary folders.
class ReviewerWorkflowTests(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, str(CLI), *map(str, args)],
            cwd=ROOT, text=True, capture_output=True, check=False,
        )

    # Check that the read-only option does not generate a report.
    def test_read_only_sample(self):
        result = self.run_cli("--no-report", SAMPLE)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("checkout-api", result.stdout)
        self.assertIn("Pending human review", result.stdout)
        self.assertNotIn("Generated report:", result.stdout)

    # Check that the reviewer can choose a separate report destination.
    def test_explicit_report_destination(self):
        with tempfile.TemporaryDirectory() as output:
            result = self.run_cli("--report-dir", output, SAMPLE)
            self.assertEqual(result.returncode, 0, result.stderr)
            reports = list(Path(output).glob("incident-*.md"))
            self.assertEqual(len(reports), 1)
            report = reports[0].read_text()
            for field in ("Evidence Context", "Alert ID", "Event time", "Image repository",
                          "Reported process user", "Parent process", "Pending analyst review"):
                self.assertIn(field, report)

    # Check that a partial alert is handled without invented context.
    def test_partial_alert_is_not_invented(self):
        with tempfile.TemporaryDirectory() as folder:
            alert = Path(folder) / "partial.json"
            alert.write_text(json.dumps({"rule": "Unknown activity"}))
            result = self.run_cli("--no-report", alert)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Not provided", result.stdout)
            self.assertIn("Unknown", result.stdout)

    # Check that malformed input produces a clear failure.
    def test_malformed_alert_fails_cleanly(self):
        with tempfile.TemporaryDirectory() as folder:
            alert = Path(folder) / "invalid.json"
            alert.write_text("[]")
            result = self.run_cli("--no-report", alert)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Alert must be a JSON object.", result.stderr)
            self.assertNotIn("Traceback", result.stderr)

    # Check that all included example alerts can be reviewed.
    def test_all_included_alerts(self):
        result = self.run_cli("--no-report")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.count("## Alert Triage:"), 3)


# Step 3: Run the test suite when this file is executed directly.
if __name__ == "__main__":
    unittest.main()
