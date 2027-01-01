# TheHive-style research analysis report: Turla Neuron (DarkNeuron)

[Walkthrough](../README.md) · [Detailed response and supporting evidence](supporting-details.md)

## Incident Response Summary

**Category:** Remote-access malware and service persistence investigation; lab severity not assigned. [CAT 0: Training and Exercises](https://www.jcs.mil/Portals/36/Documents/Library/Manuals/m651001.pdf#page=51) applies to this training case. [CAT 7: Malicious Logic (Incident)](https://www.jcs.mil/Portals/36/Documents/Library/Manuals/m651001.pdf#page=53) is illustrative only if malicious software installation is verified in a non-training environment and no higher-priority category applies. A malware alert or laboratory finding alone does not establish a production incident.

**Summary:** On **July 22, 2026 at 9:23:02 PM HST (July 23, 2026 at 07:23:02 UTC)**, the Turla Neuron analysis report was committed, documenting the July 22 controlled Windows lab investigation. Service installation, automatic startup, a local listener and host-specific directory were observed. No successful external command-and-control was recorded. Defender reported successful remediation and final checks showed the sample and service absent. This is the documented report-completion timestamp, not the independently established time of the underlying lab activity. **CAT 0: Training and Exercises.**

## The 5 Ws

- **Who:** Cyber Threat Hunter.
- **What:** Investigate the DarkNeuron sample and verify detection and remediation.
- **When:** Report completion documented **July 22, 2026 at 9:23:02 PM HST (July 23, 2026 at 07:23:02 UTC)**. The analysis date was July 22, 2026; screenshot timezone is not established. [Original completion record](https://github.com/jbanday808/ai-powered-threat-detection-platform/blob/003a92ef64234b19d934080169275ca4ebb406bb/case-studies/turla-neuron/reports/incident-report.md) · [Commit timestamp](https://github.com/jbanday808/ai-powered-threat-detection-platform/commit/003a92ef64234b19d934080169275ca4ebb406bb).
- **Where:** One disposable, isolated Windows virtual machine.
- **Why:** Distinguish actual observed behavior from static capabilities and validate cleanup.

## Evidence and limitations

| **Check** | **Verified finding** | **Limitation** |
|---|---|---|
| Report completion | [Original report](https://github.com/jbanday808/ai-powered-threat-detection-platform/blob/003a92ef64234b19d934080169275ca4ebb406bb/case-studies/turla-neuron/reports/incident-report.md) documented the investigation findings or closure; [commit recorded](https://github.com/jbanday808/ai-powered-threat-detection-platform/commit/003a92ef64234b19d934080169275ca4ebb406bb) July 22, 2026 at 9:23:02 PM HST. | Git commit establishes when the result was documented, not an exact underlying response or remediation time. |
| Lab activity | Service installation and automatic startup recorded in a controlled Windows VM. | Scoped training observations; no production compromise. |
| Network evidence | A local listener was observed with zero arrived or rejected requests. | No successful external command-and-control session was recorded. |
| Static review | Additional capabilities were identified in source analysis. | Capability alone does not establish execution. |
| Defender response | Quarantine and successful historical remediation records documented. | Historical records do not prove exhaustive system cleanliness. |
| Final verification | Sample and service absent; threat inactive in the reviewed state. | Findings apply to the laboratory snapshot and verification period. |

**Disposition:** Training investigation completed. The lab evidence supports removal or quarantine of the tested file and absence of the service in the verified state; no production compromise or attribution claim. CAT 0 is the training label; CAT 7 is not assigned as a production incident.

**Next action:** Preserve the screenshots and historical detection records; validate findings against any future authorized endpoint evidence.

**Handoff:** “Controlled Turla Neuron service activity documented. Defender reported successful remediation; final scoped checks found sample and service absent and threat inactive.”

[Evidence and screenshot index](supporting-details.md#annex-c--evidence-and-screenshot-index) · [MITRE ATT&CK mapping](supporting-details.md#annex-b--attck-mapping) · [Indicators](supporting-details.md#annex-a--key-indicators-and-artifacts) · [Detailed supporting report](supporting-details.md)
