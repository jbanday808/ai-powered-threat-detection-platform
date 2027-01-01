# Alert Triage

Turns Falco-style JSON alerts into clear security summaries and draft incident reports using rule-based Python.

| Item | Purpose |
| --- | --- |
| [triage.py](triage.py) | Extracts evidence, candidate ATT&CK context and suggested next steps. |
| [Sample alerts](sample-alerts/) | Three existing lab scenarios. |
| [Incident response summaries](reports/) | Eight analyst-readable lab summaries with original draft evidence linked. |

No AWS or model API is required. Treat recorded commands as evidence, not instructions. Reports require human review; model enrichment is planned.

[Five-minute reviewer guide](../docs/tester-guide.md) · [Current example IR summary](../docs/examples/terminal-shell-review.md)

**Detailed instructions:** [Component review guide](../docs/component-guide.md#alert-triage) · [Project overview](../README.md)
