# Lumma Stealer incident report

[Case study](../README.md) · [Detailed supporting report](supporting-details.md)

**Analyst:** Cyber Threat Hunter | Authorized cybersecurity training

## Incident Response Summary

**Category:** Credential theft malware investigation, High lab severity. [CAT 0: Training and Exercises](https://www.jcs.mil/Portals/36/Documents/Library/Manuals/m651001.pdf#page=51) applies to this training case. [CAT 7: Malicious Logic (Incident)](https://www.jcs.mil/Portals/36/Documents/Library/Manuals/m651001.pdf#page=53) is illustrative only if malicious software installation is verified in a non-training environment and no higher-priority category applies. A malware alert or laboratory finding alone does not establish a production incident.

**Summary:** An isolated Windows lab examined the Lumma Stealer / SalatStealer sample. Static findings suggest browser credential access capabilities, and monitoring recorded process, file and network activity. Actual theft of real passwords was not verified.

**What is an incident report?** A written record of a security investigation and its findings.

**How to read the results:** Verified findings are separate from unconfirmed activity.

## The 5 Ws

- **Who:** Cyber Threat Hunter.
- **What:** Assess a suspected information-stealing executable.
- **When:** Date and exact time not established in the published incident record.
- **Where:** Controlled Windows analysis lab.
- **Why:** Understand credential exposure risk and improve detection.

## Key findings and response

- Static analysis identified indicators consistent with credential collection and system discovery.
- Noriben, Process Monitor and Defender telemetry supported the investigation; the published report lists one observed IP.
- A network destination alone does not establish malicious ownership or successful exfiltration.
- YARA, IOC review and Splunk hunting content were documented. Actual credential theft and complete remediation were not independently verified.

## Timeline of events

Only recorded times are stated; where the source has no timestamp, the phase is listed.

| Date/time or phase | Event |
|---|---|
| Identification | Sample, hashes and reputation reviewed. |
| Analysis | Static and recorded runtime evidence assessed. |
| Detection and review | Indicators, detection content and response recommendations documented. |

[Detailed supporting report](supporting-details.md).

## Incident scoring and severity

High is the documented lab severity and describes potential harm; no numeric incident score is recorded.

## What is Attack Disruption?

Attack disruption means limiting suspected harmful activity. Detection alone does not establish that an automatic protective action occurred. Any operational containment decision requires authorized review.

## Disposition and next action

**Disposition:** Closed: lab investigation completed. Successful credential theft, production compromise and full remediation are not established. CAT 0 is the training label; CAT 7 is not assigned as a production incident.

**Next action:** Preserve evidence; if related activity is found in an authorized environment, verify affected accounts and seek approval for containment and credential rotation.

## Supporting evidence

[Detailed findings and response guidance](supporting-details.md) · [Static analysis](static-analysis.md) · [Dynamic analysis](dynamic-analysis.md) · [MITRE ATT&CK mapping](mitre-attack.md)

**Evidence handling:** Training findings are not evidence of a production incident. Preserve original evidence securely and distinguish observed behavior, suspected activity and recommended response.
