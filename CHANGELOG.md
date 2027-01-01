# Changelog

## Unreleased

- Refined offline triage: read and validate each input once, reject ambiguous or oversized JSON, preserve literal printable evidence, and report source SHA-256 fingerprints and missing context.
- Support multiple source-provided candidate ATT&CK technique IDs, including relevant T1003, T1609 and T1078 review contexts. Never automatically confirm an incident or technique.
- Draft incident response summaries with CAT training labels only for designated training data, the 5 Ws, evidence and limitations, disposition and analyst handoff.
- Added 26 offline evidence and triage regression checks, including an inert credential-context fixture. Existing sample JSON files remain unchanged.
- Reject non-regular input paths, retain every deduplicated source tag while capping display lists, and show mapping warnings in both terminal output and Markdown drafts. Preserve fractional timestamp precision and flag conflicting source times, distinguish escaped command controls from literal text, and restrict automatic training labels to unchanged bundled examples.
- Batch review continues past malformed records, returns a failure status when any record fails, and never overwrites an existing report.

## v0.1.0 — portfolio release

- Five-minute reviewer guide, browser-readable example report and no-report local usage.
- Rule-based triage with explicit evidence gaps, alert priority separated from confirmed severity, and human-reviewed recommended actions.
- Detection Evaluation Matrix: three offline evidence-quality scenarios and regression checks.
- Updated architecture distinguishing the historical cloud lab, implemented offline reviewer path, and planned model-backed enrichment.
- 60-second silent local workflow demo, contribution guidance, private vulnerability reporting policy, and portfolio feedback template.

This is a portfolio lab, not a production service or a deployed AI model. No AWS account is needed for the local reviewer path. Cloud publishing and deployment are separately gated.

See the [reviewer guide](docs/tester-guide.md) and [evaluation matrix](docs/detection-evaluation-matrix.md).
