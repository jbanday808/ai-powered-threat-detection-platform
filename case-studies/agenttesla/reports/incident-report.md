# AgentTesla incident report

[Case study](../README.md) · [Detailed supporting report](supporting-details.md)

**Analyst:** Cyber Threat Hunter | Authorized cybersecurity training

## Incident Response Summary

**Category:** Credential theft and possible data exfiltration, High (P2) lab assessment. [CAT 0: Training and Exercises](https://www.jcs.mil/Portals/36/Documents/Library/Manuals/m651001.pdf#page=51) applies to this training case. [CAT 7: Malicious Logic (Incident)](https://www.jcs.mil/Portals/36/Documents/Library/Manuals/m651001.pdf#page=53) is illustrative only if malicious software installation is verified in a non-training environment and no higher-priority category applies. A malware alert or laboratory finding alone does not establish a production incident.

**Summary:** The February 3, 2026 training capture recorded suspicious DNS and FTP traffic, including two successful file uploads. Separate static analysis supported AgentTesla classification. The investigation is documented; no production incident or confirmed exposure of actual credentials is established.

**What is an incident report?** A written record of a security investigation and its findings.

**How to read the results:** Verified findings are separate from unconfirmed activity.

## The 5 Ws

- **Who:** Cyber Threat Hunter.
- **What:** Investigate possible AgentTesla beaconing and outbound file transfer.
- **When:** February 3, 2026, approximately 16:13–16:14 UTC in the historical capture; separate June 18, 2026 lab review evidence.
- **Where:** One suspected workstation in a historical training capture and an isolated analysis environment.
- **Why:** Assess whether network activity indicated potential credential or contact exposure.

## Key findings and response

- Zeek captured DNS, HTTP and FTP traffic; the FTP server returned successful transfer responses for two uploads.
- The file-name patterns suggest possible password and contact collection; file contents and actual account exposure were not verified.
- Suricata alerts and a YARA match supported detection. The YARA sample was separately identified, not proven to be the exact executable in the capture.
- Splunk training data demonstrated search and correlation; it does not independently confirm the historical compromise.

## Timeline of events

Only recorded times are stated; where the source has no timestamp, the phase is listed.

| Date/time or phase | Event |
|---|---|
| Feb 3, 2026, ~16:13 UTC | Suspicious external DNS and web activity observed in the historical capture. |
| Feb 3, 2026, ~16:13–16:14 UTC | FTP uploads recorded with successful transfer responses. |
| June 18, 2026 (lab review) | Static sample reputation, YARA, Zeek, Suricata and Splunk evidence reviewed; exact review times are not established for all steps. |

[Detailed supporting report](supporting-details.md).

## Incident scoring and severity

High (P2) reflects potential credential exposure in the training case; no Defender priority score is recorded.

## What is Attack Disruption?

Attack disruption means limiting suspected harmful activity. Detection alone does not establish that an automatic protective action occurred. Any operational containment decision requires authorized review.

## Disposition and next action

**Disposition:** Training investigation complete; documented evidence supports suspicious network transfers and AgentTesla indicators. No live endpoint containment, password reset or recovery was verified. CAT 0 is the training label; CAT 7 is not assigned as a production incident.

**Next action:** Preserve sanitized evidence. If corresponding activity is found in an authorized environment, verify the affected accounts, corroborate endpoint evidence and escalate containment decisions.

## Supporting evidence

[Detailed findings and response guidance](supporting-details.md) · [23 numbered evidence figures](../evidence.md) · [MITRE ATT&CK mapping](mitre-attack.md) · [Splunk detection review](splunk-detection.md)

**Evidence handling:** Training findings are not evidence of a production incident. Preserve original evidence securely and distinguish observed behavior, suspected activity and recommended response.
