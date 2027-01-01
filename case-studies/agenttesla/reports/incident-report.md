# TheHive-style research analysis report: AgentTesla

[Walkthrough](../README.md) · [Detailed response and supporting evidence](supporting-details.md)

## Incident Response Summary

**Category:** Credential theft and possible data exfiltration, High (P2) lab assessment. [CAT 0: Training and Exercises](https://www.jcs.mil/Portals/36/Documents/Library/Manuals/m651001.pdf#page=51) applies to this training case. [CAT 7: Malicious Logic (Incident)](https://www.jcs.mil/Portals/36/Documents/Library/Manuals/m651001.pdf#page=53) is illustrative only if malicious software installation is verified in a non-training environment and no higher-priority category applies. A malware alert or laboratory finding alone does not establish a production incident.

**Summary:** On **June 19, 2026 at 11:08:34 AM HST (June 19, 2026 at 21:08:34 UTC)**, the completed AgentTesla incident report was committed, documenting suspicious DNS and FTP traffic from the February 3, 2026 training capture, including two successful file uploads. Separate static analysis supported AgentTesla classification; actual credential exposure was not verified. No production incident was established. This is the documented report-completion timestamp, not the independently established time of the underlying lab activity. **CAT 0: Training and Exercises.**

## The 5 Ws

- **Who:** Cyber Threat Hunter.
- **What:** Investigate possible AgentTesla beaconing and outbound file transfer.
- **When:** Report completion documented **June 19, 2026 at 11:08:34 AM HST (June 19, 2026 at 21:08:34 UTC)**. Historical traffic was recorded February 3, 2026 UTC; additional lab review on June 18. [Original completion record](https://github.com/jbanday808/ai-powered-threat-detection-platform/blob/8d295317e74085a6ed6325b756e4307d8332eec2/case-studies/agenttesla/reports/incident-report.md) · [Commit timestamp](https://github.com/jbanday808/ai-powered-threat-detection-platform/commit/8d295317e74085a6ed6325b756e4307d8332eec2).
- **Where:** One suspected workstation in a historical training capture and an isolated analysis environment.
- **Why:** Assess whether network activity indicated potential credential or contact exposure.

## Evidence and limitations

| **Check** | **Verified finding** | **Limitation** |
|---|---|---|
| Report completion | [Original report](https://github.com/jbanday808/ai-powered-threat-detection-platform/blob/8d295317e74085a6ed6325b756e4307d8332eec2/case-studies/agenttesla/reports/incident-report.md) documented the investigation findings or closure; [commit recorded](https://github.com/jbanday808/ai-powered-threat-detection-platform/commit/8d295317e74085a6ed6325b756e4307d8332eec2) June 19, 2026 at 11:08:34 AM HST. | Git commit establishes when the result was documented, not an exact underlying response or remediation time. |
| Historical network capture | February 3, 2026 suspicious DNS and HTTP traffic was recorded. | Historic lab traffic; no production compromise confirmed. |
| FTP activity | Two file uploads received successful server responses. | File contents and actual credential exposure not established. |
| Static sample | Separate AgentTesla sample matched static detection indicators. | Not proven to be the exact executable from the network capture. |
| Detection engineering | Zeek, Suricata, Splunk and YARA supported the defensive review. | Splunk training data and derived reports are not independent confirmation. |
| Response | Investigation evidence and proposed next steps documented. | No live containment, credential rotation or recovery verified. |

**Disposition:** Training investigation complete; documented evidence supports suspicious network transfers and AgentTesla indicators. No live endpoint containment, password reset or recovery was verified. CAT 0 is the training label; CAT 7 is not assigned as a production incident.

**Next action:** Preserve sanitized evidence. If corresponding activity is found in an authorized environment, verify the affected accounts, corroborate endpoint evidence and escalate containment decisions.

**Handoff:** “AgentTesla-associated traffic and two FTP uploads documented. Actual credential exposure is unverified; source and sample evidence remain separate.”

[Sanitized screenshot evidence](../evidence.md) · [MITRE ATT&CK mapping](mitre-attack.md) · [Safety guidance](../references/SAFETY.md) · [Detailed supporting report](supporting-details.md)
