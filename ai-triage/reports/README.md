# Incident response reports

Eight historical lab examples, reformatted as short analyst-readable incident response summaries. They illustrate triage, not confirmed incidents.

| Report | Focus |
|---|---|
| [incident-20260617T055921143614Z.md](incident-20260617T055921143614Z.md) | Container shell activity |
| [incident-20260617T055931164616Z.md](incident-20260617T055931164616Z.md) | Kubernetes exec activity |
| [incident-20260617T055931172793Z.md](incident-20260617T055931172793Z.md) | Container shell activity |
| [incident-20260617T055931180983Z.md](incident-20260617T055931180983Z.md) | Unexpected configuration-directory write |
| [incident-20260617T233828226865Z.md](incident-20260617T233828226865Z.md) | Kubernetes exec activity |
| [incident-20260618T052137138907Z.md](incident-20260618T052137138907Z.md) | Unexpected configuration-directory write |
| [terminal-shell-report.md](terminal-shell-report.md) | Container shell activity |
| [write-under-etc-report.md](write-under-etc-report.md) | Unexpected configuration-directory write |

Each report uses the same format: summary, the 5 Ws, findings, timeline, severity, disposition, next action and supporting evidence.

Original files are preserved byte-for-byte in [historical](historical/README.md). Duplicate drafts are not separate incidents. The actual current [browser-readable generated example](../../docs/examples/terminal-shell-review.md) and [reviewer guide](../../docs/tester-guide.md) demonstrate the existing triage engine without AWS. The engine itself was not changed by this documentation update.
