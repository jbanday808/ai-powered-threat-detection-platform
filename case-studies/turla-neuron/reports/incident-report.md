# Turla Neuron (DarkNeuron) incident report

[Case study](../README.md) · [Detailed supporting report](supporting-details.md)

**Analyst:** Cyber Threat Hunter | Authorized cybersecurity training

## Incident Response Summary

**Category:** Remote-access malware and service persistence investigation; lab severity not assigned. [CAT 0: Training and Exercises](https://www.jcs.mil/Portals/36/Documents/Library/Manuals/m651001.pdf#page=51) applies to this training case. [CAT 7: Malicious Logic (Incident)](https://www.jcs.mil/Portals/36/Documents/Library/Manuals/m651001.pdf#page=53) is illustrative only if malicious software installation is verified in a non-training environment and no higher-priority category applies. A malware alert or laboratory finding alone does not establish a production incident.

**Summary:** On July 22, 2026, an isolated Windows lab examined Turla Neuron. Service installation, automatic startup, a local listener and a host-specific directory were observed. No incoming requests or successful external command-and-control traffic were recorded. Defender reported successful remediation and final verification showed the sample and service absent.

**What is an incident report?** A written record of a security investigation and its findings.

**How to read the results:** Verified findings are separate from unconfirmed activity.

## The 5 Ws

- **Who:** Cyber Threat Hunter.
- **What:** Investigate the DarkNeuron sample and verify detection and remediation.
- **When:** July 22, 2026; times in the underlying screenshots, timezone not established.
- **Where:** One disposable, isolated Windows virtual machine.
- **Why:** Distinguish actual observed behavior from static capabilities and validate cleanup.

## Key findings and response

- Service installation and automatic startup were observed during the controlled run.
- An active local request queue recorded zero arrived or rejected requests; no successful external command-and-control was observed.
- Static inspection identified additional capabilities; these were not all exercised during the run.
- Defender recorded successful remediation. Final checks showed the sample and service absent and the threat inactive.

## Timeline of events

Only recorded times are stated; where the source has no timestamp, the phase is listed.

| Date/time or phase | Event |
|---|---|
| July 22, 8:55 AM (screenshot time) | Pre-analysis recovery snapshot documented. |
| July 22, ~9:43 AM (screenshot time) | Controlled service and host-specific storage activity documented. |
| July 22, after analysis | Defender quarantine and successful historical remediation records reviewed. |
| Final verification | Sample and service absent; threat inactive. Exact final time not established in the summary. |

[Detailed supporting report](supporting-details.md).

## Incident scoring and severity

The report does not assign a numeric Defender incident score or severity. Persistence and potential remote access are the main risks.

## What is Attack Disruption?

Attack disruption means limiting suspected harmful activity. Detection alone does not establish that an automatic protective action occurred. Any operational containment decision requires authorized review.

## Disposition and next action

**Disposition:** Training investigation completed. The lab evidence supports removal or quarantine of the tested file and absence of the service in the verified state; no production compromise or attribution claim. CAT 0 is the training label; CAT 7 is not assigned as a production incident.

**Next action:** Preserve the screenshots and historical detection records; validate findings against any future authorized endpoint evidence.

## Supporting evidence

[Detailed findings and response guidance](supporting-details.md) · [Numbered evidence and screenshots](supporting-details.md#annex-c--evidence-and-screenshot-index) · [Indicators](supporting-details.md#annex-a--key-indicators-and-artifacts) · [ATT&CK mapping](supporting-details.md#annex-b--attck-mapping)

**Evidence handling:** Training findings are not evidence of a production incident. Preserve original evidence securely and distinguish observed behavior, suspected activity and recommended response.
