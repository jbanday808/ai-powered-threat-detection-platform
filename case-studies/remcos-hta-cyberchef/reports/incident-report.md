# RemcosRAT HTA incident report

[Case study](../README.md) · [Detailed supporting report](supporting-details.md)

**Analyst:** Cyber Threat Hunter | Authorized cybersecurity training

## Incident Response Summary

**Category:** Remote-access malware investigation; lab severity not assigned in the source report. [CAT 0: Training and Exercises](https://www.jcs.mil/Portals/36/Documents/Library/Manuals/m651001.pdf#page=51) applies to this training case. [CAT 7: Malicious Logic (Incident)](https://www.jcs.mil/Portals/36/Documents/Library/Manuals/m651001.pdf#page=53) is illustrative only if malicious software installation is verified in a non-training environment and no higher-priority category applies. A malware alert or laboratory finding alone does not establish a production incident.

**Summary:** A concealed HTA-based threat was investigated in an isolated Windows lab. Monitoring recorded an attempted external HTTP connection and Microsoft Defender reported remediation. Final checks found no active RemcosRAT or Caspol process and no observed persistence.

**What is an incident report?** A written record of a security investigation and its findings.

**How to read the results:** Verified findings are separate from unconfirmed activity.

## The 5 Ws

- **Who:** Cyber Threat Hunter.
- **What:** Investigate suspicious script activity and verify the reported endpoint response.
- **When:** Date and exact time not established in the published incident record.
- **Where:** Isolated Windows malware-analysis virtual machine.
- **Why:** Determine whether a remote-access threat remained active after detection.

## Key findings and response

- Static inspection identified concealed script and memory-loading indicators.
- Noriben recorded an external HTTP connection attempt.
- Microsoft Defender reported detection and remediation; no active RemcosRAT or Caspol process was found in the reported final checks.
- No persistence was observed in the reviewed evidence. Successful remote attacker access was not established.

## Timeline of events

Only recorded times are stated; where the source has no timestamp, the phase is listed.

| Date/time or phase | Event |
|---|---|
| Identification | Suspicious HTA and static evidence reviewed. |
| Detection | Monitoring recorded an external connection attempt and Defender reported remediation. |
| Verification | Process and persistence checks found no continuing activity in the reviewed evidence. |

[Detailed supporting report](supporting-details.md).

## Incident scoring and severity

The source report does not assign a severity or numeric Microsoft Defender priority score.

## What is Attack Disruption?

Attack disruption means limiting suspected harmful activity. Detection alone does not establish that an automatic protective action occurred. Any operational containment decision requires authorized review.

## Disposition and next action

**Disposition:** Training investigation completed; reported remediation and final checks support no observed continuing activity. They do not prove exhaustive eradication. CAT 0 is the training label; CAT 7 is not assigned as a production incident.

**Next action:** Preserve the record and reconcile remediation evidence. Use authorized endpoint and network monitoring for any future matching activity.

## Supporting evidence

[Detailed findings and response guidance](supporting-details.md) · [Static analysis](static-analysis.md) · [Dynamic analysis](dynamic-analysis.md) · [MITRE ATT&CK mapping](mitre-attack.md)

**Evidence handling:** Training findings are not evidence of a production incident. Preserve original evidence securely and distinguish observed behavior, suspected activity and recommended response.
