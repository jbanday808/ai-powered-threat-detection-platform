# Incident Report: Unexpected configuration-directory write

[Report index](README.md) · [Annotated historical draft (original linked)](historical/write-under-etc-report.md)

**Analyst:** Cyber Threat Hunter | Portfolio training example

## Incident Response Summary

**Category:** Container runtime security, WARNING source alert priority. [CAT 0: Training and Exercises](https://www.jcs.mil/Portals/36/Documents/Library/Manuals/m651001.pdf#page=51) applies to this portfolio lab. [CAT 9: Explained Anomaly (Event)](https://www.jcs.mil/Portals/36/Documents/Library/Manuals/m651001.pdf#page=53) is an illustrative disposition only if further investigation establishes non-malicious activity and no other category applies.

**Summary:** On a date not recorded in the original evidence, the historical draft recorded a configuration-directory write in the example Kubernetes workload. The activity could represent routine testing or an unexpected change. This draft is for human review; unauthorized activity has not been confirmed.

**What is an incident report?** A written record of a security investigation and its findings.

**How to read the results:** This historical draft describes one example alert; independent evidence and human review are required before confirming an incident.

## The 5 Ws

- **Who:** Cyber Threat Hunter; the initiating person or API identity was not established in the historical draft.
- **What:** A reported write under `/etc` within a container; candidate MITRE ATT&CK technique T1037 (candidate only; a reported write does not establish persistence).
- **When:** The original historical report does not record an event or report timestamp.
- **Where:** Lab namespace `production`, pod `checkout-api-6f7c9d9f9d-2k7mx`, container `checkout-api`.
- **Why:** Determine whether the reported write was part of authorized maintenance or an unauthorized change.

## Key findings and response

- The source alert reports WARNING priority and unexpected configuration-directory write.
- Candidate MITRE ATT&CK mapping: T1037 (historical candidate; a write alone does not establish initialization-script persistence).
- Check the affected file against the expected configuration and deployment record.
- No compromise, containment, credential exposure or recovery action is confirmed by this draft.

## Timeline of events

| Date/time or phase | Event |
|---|---|
| Alert time not established | Example alert recorded in the historical draft. |
| Historical report preparation | Draft prepared for analyst review. |
| Pending review | Confirm the activity owner, authorization and supporting evidence. |

## Incident scoring and severity

WARNING is the source alert priority, not a final incident severity or Microsoft Defender priority score.

## What is Attack Disruption?

Limiting suspected harmful activity after it is identified. No automatic containment or response was performed by this report.

## Disposition and next action

**Disposition:** Inconclusive; pending human review. CAT 9 is not assigned because the activity owner and authorization have not been independently verified. This training example is not proof of compromise.

**Next action:** Preserve the alert, compare with authorized activity records and corroborate with independent telemetry. Obtain approval before any containment action.

## Supporting evidence

[Annotated historical draft (original linked)](historical/write-under-etc-report.md) · [Related sample alert](../sample-alerts/write-under-etc-t1037.json) · [Reviewer guide](../../docs/tester-guide.md)

**Evidence handling:** The related fixture is an example, not verified provenance for this historical report. Repeated drafts with matching context do not establish separate incidents.
