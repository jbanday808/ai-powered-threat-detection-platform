# Cloud Incident Response

Incident response is the process of investigating a security alert, deciding whether there is a real problem, and documenting an authorized response.

**Current platform:** local rule-based Python creates a draft from Falco-style JSON. Model-backed enrichment is planned. The tool does not deploy workloads, modify AWS or perform containment.

## Step-by-step reviewer workflow

| Step | What to do | Expected result |
|---|---|---|
| 1. Detect | Open a [sample alert](../ai-triage/sample-alerts/terminal-shell-t1059.json). | Identify what was reported and when. |
| 2. Preserve | Keep the original JSON unchanged. | Evidence can be checked later. |
| 3. Triage | Follow the [five-minute reviewer guide](tester-guide.md). | A local draft report is produced. |
| 4. Investigate | Compare the source alert, workload context, authorized activity and any independent logs. | Facts and missing evidence are documented separately. |
| 5. Decide | Record whether unauthorized activity is confirmed, ruled out or still inconclusive. | A human-owned disposition. |
| 6. Respond | If confirmed, escalate to the authorized incident owner for containment and recovery. | Approved next action, not an automatic operation. |
| 7. Document | Use the standard [IR summary](examples/terminal-shell-review.md). | Another analyst can understand and review the evidence. |

## Incident report format

Every formatted summary includes the incident response summary, the 5 Ws (Who, What, When, Where, Why), key findings, timeline, severity, attack-disruption context, disposition, next action and links to evidence.

- [Example container shell IR summary](examples/terminal-shell-review.md) and its [original generated output](examples/terminal-shell-generated-report.md).
- [Eight historical triage summaries](../ai-triage/reports/README.md).
- [Six case-study incident reports](../case-studies/README.md).

No AWS deployment is needed. On an already-running, authorized lab, Falco and GuardDuty evidence may be compared with workload and audit records. An alert or a generated summary alone is not proof of compromise.

[Complete reviewer and analyst guide](portfolio-guide.md) · [Detection evaluation](detection-evaluation-matrix.md)
