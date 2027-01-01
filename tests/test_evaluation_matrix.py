"""Verify the evidence/report contract, not real-world detection accuracy."""
import importlib.util
from pathlib import Path
import unittest


# Step 1: Load the local triage module and locate the included test records.
ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("triage", ROOT / "ai-triage" / "triage.py")
TRIAGE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(TRIAGE)


# Step 2: Group the three controlled reporting scenarios.
class EvaluationMatrixTests(unittest.TestCase):
    def review(self, path):
        analysis = TRIAGE.analyze_alert(ROOT / path)
        report = TRIAGE.report_markdown(analysis)
        self.assertIn("Pending analyst review", report)
        self.assertIn("No containment, restart, or deployment has been performed", report)
        return analysis, report

    # Check that maintenance activity still requires authorization review.
    def test_expected_maintenance_requires_verification(self):
        analysis, report = self.review("evaluation/fixtures/expected-maintenance.json")
        self.assertEqual(analysis["context"]["namespace"], "demo-staging")
        self.assertEqual(analysis["context"]["user"], "lab-operator")
        self.assertEqual(analysis["technique"], "Unknown")
        self.assertIn("whether a change or maintenance window explains it", report)

    # Check that the suspicious alert retains the supplied evidence.
    def test_suspicious_sample_preserves_context(self):
        analysis, report = self.review("ai-triage/sample-alerts/terminal-shell-t1059.json")
        self.assertEqual(analysis["context"]["alert_id"], "falco-alert-terminal-shell-t1059")
        self.assertEqual(analysis["context"]["severity"], "WARNING")
        self.assertEqual(analysis["context"]["image_repository"], "example/checkout-api")
        self.assertEqual(analysis["technique"], "T1059")
        self.assertIn("candidate mapping from the alert", report)
        self.assertIn("source alert priority; not a confirmed incident severity", report)

    # Check that missing information is marked rather than invented.
    def test_incomplete_record_does_not_invent_context(self):
        analysis, report = self.review("evaluation/fixtures/incomplete-context.json")
        for key in ("namespace", "pod", "container", "image_repository", "user", "parent"):
            self.assertEqual(analysis["context"][key], "Not provided")
        self.assertEqual(analysis["technique"], "Unknown")
        self.assertIn("do not infer missing facts", report)


# Step 3: Run the local checks only when this file is executed directly.
if __name__ == "__main__":
    unittest.main()
