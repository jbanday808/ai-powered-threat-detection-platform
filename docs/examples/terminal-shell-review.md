# Incident Report: Container shell activity

[IR report index](../../ai-triage/reports/README.md) · [Current generated draft](terminal-shell-current-report.md) · [Original generated report](terminal-shell-generated-output.md) · [Source alert](../../ai-triage/sample-alerts/terminal-shell-t1059.json)

**Analyst:** Cyber Threat Hunter | Portfolio lab example

## Incident Response Summary

**Category:** Container runtime security, WARNING source alert priority. [CAT 0: Training and Exercises](https://www.jcs.mil/Portals/36/Documents/Library/Manuals/m651001.pdf#page=51) applies to this portfolio lab. [CAT 9: Explained Anomaly (Event)](https://www.jcs.mil/Portals/36/Documents/Library/Manuals/m651001.pdf#page=53) is an illustrative disposition only if further investigation establishes non-malicious activity and no other category applies.

**Summary:** On **June 17, 2026 at 15:10:22 UTC (5:10:22 AM HST)**, according to the top-level timestamp, the sample alert reported a shell process in the checkout application container. The separate event-time field records **17:50:22 UTC (7:50:22 AM HST)**; this conflict requires validation. The local rule-based triage tool generated a draft for human review. Unauthorized activity has not been confirmed. **CAT 0: Training and Exercises.**

**What is an incident report?** A written record of a security investigation and its findings.

**How to read the results:** The source alert and generated report describe the same evidence. Neither proves compromise without additional validation.

## The 5 Ws

- **Who:** Cyber Threat Hunter; the alert reports the in-container process user as `root`, but the initiating person or API identity is unknown.
- **What:** A shell process (`sh`) was reported inside a container; candidate MITRE ATT&CK technique T1059.
- **When:** June 17, 2026, 15:10:22 UTC (5:10:22 AM HST) from the top-level alert timestamp; event-time field reports 17:50:22 UTC (7:50:22 AM HST). Original event time requires reconciliation.
- **Where:** Lab namespace `production`, pod `checkout-api-6f7c9d9f9d-2k7mx`, container `checkout-api`.
- **Why:** Determine whether the activity was expected troubleshooting or unauthorized access.

## Key findings and response

- Source rule: AI Shell Spawned Inside Container; alert ID `falco-alert-terminal-shell-t1059`.
- The sample identifies container image `example/checkout-api:1.4.2` and parent process `containerd-shim`; observed file path was not provided.
- Two timestamp fields differ by 2 hours and 40 minutes; verify the actual event time before building a timeline.
- The candidate technique and WARNING priority are alert context, not proof of malicious behavior.
- No additional commands, account authorization, exposure or compromise are established by this single alert.

## Timeline of events

Times are UTC and HST where recorded.

| Date/time or phase | Event |
|---|---|
| June 17, 2026, 15:10:22 UTC / 5:10:22 AM HST | Top-level timestamp reports shell activity; the source event-time field separately reports 17:50:22 UTC / 7:50:22 AM HST. |
| Offline triage | Rule-based helper creates a draft report from the included JSON. |
| Pending analyst review | Validate the activity owner and maintenance history; review independent telemetry. |

## Incident scoring and severity

WARNING is the source alert priority, not a confirmed incident severity or Microsoft Defender priority score. T1059 is a candidate mapping from the alert tags.

## What is Attack Disruption?

Attack disruption limits suspected harmful activity. This offline example does not perform containment, restart a workload or deploy AWS resources.

## Disposition and next action

**Disposition:** Inconclusive; pending human review. CAT 9 is not assigned because the initiating identity and authorization of the shell activity have not been verified. If independent evidence confirms routine, authorized troubleshooting and no other category applies, CAT 9 would illustrate an explained anomaly in a non-training setting.

**Next action:** Preserve the alert, validate whether the shell was authorized, review the relevant audit and runtime evidence, and escalate any confirmed unauthorized activity to the authorized incident owner.

**Handoff:** “Synthetic shell alert reviewed. Source timestamps conflict; authorization and impact remain unverified.”

## Supporting evidence

[Raw sample alert](../../ai-triage/sample-alerts/terminal-shell-t1059.json) · [Current generated draft](terminal-shell-current-report.md) · [Original generated report](terminal-shell-generated-output.md) · [Five-minute reviewer guide](../tester-guide.md) · [Detection Evaluation Matrix](../detection-evaluation-matrix.md)

**Evidence handling:** This is the single formatted analyst summary of a synthetic alert. The exact original generated output is preserved separately; it is not an additional incident. No model execution, cloud deployment or autonomous incident response was performed.
