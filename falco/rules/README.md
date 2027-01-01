# Falco Detection Rules

The [custom rules file](custom-rules.yaml) tells the monitoring tool which unusual activities to report.

| Rule area | Why analysts review it |
|---|---|
| Container shell activity | Could be troubleshooting or unauthorized access. |
| Sensitive credential-related access | May put account information at risk. |
| Configuration-directory change | May be approved maintenance or an unexpected change. |
| Interactive Kubernetes-like activity | Needs verification against approved administration records. |

Rule priority helps decide what to review first. MITRE ATT&CK tags describe possible behaviors; they do not confirm an incident or successful attacker activity.

**How to review:** Read the source rules and compare [existing sample alerts](../../ai-triage/sample-alerts/README.md) with their [IR summaries](../../ai-triage/reports/README.md). No live activity or attack simulation is needed.

[Detailed runtime review](../../docs/falco-runtime-detection.md) · [Incident response guide](../../docs/cloud-incident-response.md)
