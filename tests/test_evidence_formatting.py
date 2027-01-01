"""Regression checks for evidence display; input is synthetic text, never executed."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("triage", ROOT / "ai-triage" / "triage.py")
TRIAGE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(TRIAGE)


class EvidenceFormattingTests(unittest.TestCase):
    def test_preserves_interior_spaces_in_observed_evidence(self):
        observed = 'example "a  b"'
        with tempfile.TemporaryDirectory() as folder:
            alert = Path(folder) / "synthetic.json"
            alert.write_text(json.dumps({"rule": "Example activity", "output_fields": {"proc.cmdline": observed}}))
            analysis = TRIAGE.analyze_alert(alert)
            self.assertEqual(analysis["context"]["command"], observed)
            self.assertIn(observed, TRIAGE.triage_output(analysis))
            self.assertIn("```text\n" + observed + "\n```", TRIAGE.report_markdown(analysis))

    def test_markdown_sensitive_punctuation_remains_literal(self):
        cases = {
            "---": r"\-\-\-",
            "+ observed activity": r"\+ observed activity",
            "1. observed command": r"1\. observed command",
        }
        for value, expected in cases.items():
            with self.subTest(value=value):
                self.assertEqual(TRIAGE.markdown_text(value), expected)

    def test_command_containing_backticks_retains_text_fence(self):
        value = "synthetic ``` sample"
        self.assertEqual(TRIAGE.markdown_evidence(value), "````text\nsynthetic ``` sample\n````")


if __name__ == "__main__":
    unittest.main()
