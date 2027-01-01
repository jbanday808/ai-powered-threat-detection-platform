# Incident Report: Container shell activity (generated example)

[Report index](../../ai-triage/reports/README.md) · [Original generated output](terminal-shell-generated-output.md) · [Source alert](../../ai-triage/sample-alerts/terminal-shell-t1059.json)

**Analyst:** Cyber Threat Hunter | Portfolio training example

## Incident Response Summary

**Category:** Container runtime security, WARNING source alert priority. [CAT 0: Training and Exercises](https://www.jcs.mil/Portals/36/Documents/Library/Manuals/m651001.pdf#page=51) applies to this portfolio lab. [CAT 9: Explained Anomaly (Event)](https://www.jcs.mil/Portals/36/Documents/Library/Manuals/m651001.pdf#page=53) is illustrative only if independent investigation establishes non-malicious activity and no other category applies.

**Summary:** On **June 17, 2026 at 15:10:22 UTC (5:10:22 AM HST)**, according to the alert's top-level timestamp, the sample reported a shell process in the checkout application container. The separate event-time field records **17:50:22 UTC (7:50:22 AM HST)**, a 2-hour-40-minute discrepancy that requires validation. The local triage helper generated a draft for human review; unauthorized activity has not been confirmed. **CAT 0: Training and Exercises.**

**What is an incident report?** A written record of a security investigation and its findings.

**How to read the results:** The original JSON and generated report describe the same example data. They are not independent proof of compromise.

## The 5 Ws

- **Who:** Cyber Threat Hunter; the sample reports the process user as `root`, but the initiating identity is unknown.
- **What:** A shell process was reported inside a container; candidate MITRE ATT&CK technique T1059.
- **When:** The top-level timestamp is June 17, 2026 at 15:10:22 UTC (5:10:22 AM HST); the event-time field differs. Actual event time requires verification.
- **Where:** Example namespace `production`, pod `checkout-api-6f7c9d9f9d-2k7mx`, container `checkout-api`.
- **Why:** Determine whether the reported activity was expected maintenance or unauthorized access.

## Evidence and limitations

| Check | Recorded finding | Limitation |
|---|---|---|
| Source alert | WARNING priority and container shell activity. | Priority is not confirmed incident severity. |
| Time | Two source fields disagree by 2 hours 40 minutes. | Verify the original timestamp before constructing an incident timeline. |
| Identity | Reported process user is root. | Initiating person or API identity is not confirmed. |
| ATT&CK | T1059 is a candidate supplied by the alert. | Does not establish malicious execution. |

**Disposition:** Inconclusive; pending human review. CAT 9 is not assigned.

**Next action:** Preserve the alert, reconcile its timestamps, validate authorization and corroborate with independent telemetry before escalating any response.

**Handoff:** “Synthetic shell alert reviewed. Source timestamps conflict; authorization and impact remain unverified.”

[Exact original generated output](terminal-shell-generated-output.md) · [Example IR summary](terminal-shell-review.md) · [Reviewer guide](../tester-guide.md)

**Evidence handling:** This is an analyst-formatted view of the historical generated draft. The original generated output is linked separately and preserved byte-for-byte.
