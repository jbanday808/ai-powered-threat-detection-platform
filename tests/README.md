# Automated Tests

Automated checks help verify that the alert-to-report workflow behaves as expected.

| File | Purpose |
| --- | --- |
| [test_triage.py](test_triage.py) | Original triage tests |
| [test_reviewer_workflow.py](test_reviewer_workflow.py) | Local reviewer checks |
| [test_evaluation_matrix.py](test_evaluation_matrix.py) | Controlled scenario checks |
| [test_evidence_formatting.py](test_evidence_formatting.py) | Fourteen offline checks for evidence fidelity, input safety, candidate tags, report format and batch handling |

The published v0.1.0 release contains 11 tests. The refined triage suite contains 37 checks (11 existing plus 26 new), covering input-path validation, timestamp conflicts and precision, evidence formatting, mapping displays and training-label provenance. Results measure reporting behavior, not production accuracy.

**Detailed instructions:** [Component review guide](../docs/component-guide.md#automated-tests) · [Project overview](../README.md)
