# Alert Triage

The local Python triage helper reads Falco-style JSON, preserves source evidence, identifies supplied candidate ATT&CK tags and prepares a draft for analyst review. Falco or another authorized upstream sensor produces the alert; the script does not detect new network activity, run telemetry commands, call AWS or execute response actions.

| Item | Purpose |
|---|---|
| [triage.py](triage.py) | Bounded input validation, evidence fingerprint, source-tag review and reports. |
| [Sample alerts](sample-alerts/) | Three unchanged example records; additional synthetic credential-context evaluation is linked. |
| [Incident response summaries](reports/) | Eight analyst-readable lab reports with historical sources linked. |

## Review in three steps

**Step 1 — Inspect the included sample alerts.**

```bash
python3 ai-triage/triage.py --no-report
```

**Step 2 — Generate a report in a separate folder.**

```bash
python3 ai-triage/triage.py --report-dir reviewer-output ai-triage/sample-alerts/terminal-shell-t1059.json
```

**Step 3 — Compare the report with the original JSON.** The 5 Ws, evidence and limitations, CAT classification context and handoff are drafted for human review. A source SHA-256 identifies the input; it does not independently establish activity or authenticity.

For copied, authorized training records outside the bundled fixture directories, use the explicit `--lab` flag to label the review as training; otherwise category remains unassigned. Source priority, ATT&CK candidates and evidence gaps are separate from the analyst's incident disposition. Invalid files are reported, and valid files in the batch can still be reviewed.

[Five-minute reviewer guide](../docs/tester-guide.md) · [Current example IR summary](../docs/examples/terminal-shell-review.md) · [Refined generated draft](../docs/examples/terminal-shell-current-report.md)
