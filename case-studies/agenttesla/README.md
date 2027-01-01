# Detecting Beaconing Malware - AgentTesla

[Incident Response Summary](reports/incident-report.md) · [Investigation evidence (23 figures)](evidence.md) · [Analysis reports](reports/) · [Detection rules](rules/)

## Project Overview

A defensive training investigation of AgentTesla, malware designed to steal saved information. The case reviews suspicious network communication, repeated DNS activity and FTP file uploads. No production compromise is claimed.

## Tools Used

| Tool | What it does |
|---|---|
| Zeek | Turns network traffic into readable logs. |
| Suricata | Flags suspicious network behavior. |
| YARA | Identifies file characteristics associated with malware. |
| Splunk | Searches and connects related security events. |
| MITRE ATT&CK | Organizes possible attacker behavior into a common framework. |

## Investigation Workflow

1. Review the historical packet capture and indicator list.
2. Correlate DNS, HTTP, FTP and connection logs in Zeek.
3. Review Suricata alerts and Splunk search results.
4. Validate static indicators using the separately controlled sample and YARA.
5. Record confirmed observations, evidence gaps and recommended response.

## Key Findings

- February 3, 2026 lab traffic contained suspicious DNS lookups and two successful FTP uploads. File-name patterns suggested possible password and contact collection; the file contents were not established.
- The separately reviewed AgentTesla sample matched a YARA rule. The sample reputation and hash do not establish that it was the exact executable in the historical network capture.
- Splunk lab data illustrated repeated DNS communication and FTP upload detection. The results are training data, not independent proof of compromise.
- Recommended response: validate affected accounts, preserve evidence and escalate containment decisions to an authorized incident owner.

[See the 5 Ws, timeline, disposition and supporting report](reports/incident-report.md).

## Investigation Evidence

[View all 23 numbered figures and explanations](evidence.md). Analyst name, hostnames, credentials and other identifying details have been masked in public evidence. Indicators relevant to defensive analysis remain visible where appropriate.

## Safety Notice

For authorized defensive research and portfolio review only. No malware samples or malware execution instructions are provided here. The current public evidence images are sanitized; earlier repository versions may contain unredacted material.
