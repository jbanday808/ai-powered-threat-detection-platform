# AgentTesla Investigation Evidence

[Back to the case study](README.md) · [Incident response summary](reports/incident-report.md)

**Evidence handling:** Opaque redaction masks conceal analyst usernames, hostnames, account credentials, victim identifiers and direct payload-location identifiers. The remaining evidence is unchanged. Review the original private records only in an authorized environment. Screenshots and derived reports are not independent observations.

### 1. Sample Identification

![Figure 1. AgentTesla infection chain diagram](../../img/agenttesla/agent-tesla-infection-chain-diagram.png)

Figure 1 is an explanatory diagram, not a direct record of each stage. The phishing delivery and credential collection are assessments rather than independently verified events.

![Figure 2. AgentTesla sample archive reference](../../img/agenttesla/inv.-5234353-rar-agent-tesla.png)

Figure 2 documents the sample reference used for controlled defensive identification.

![Figure 3. Windows executable identification](../../img/agenttesla/agent-tesla-windows-executable.png)

Figure 3 shows the file type evidence used to identify the sample as a Windows executable.

![Figure 4. SHA-256 hash evidence](../../img/agenttesla/agent-tesla-sha-256-hash.png)

Figure 4 captures the SHA-256 hash used to track and validate the controlled sample.

### 2. IOC Analysis

![Figure 5. AgentTesla IOC list](../../img/agenttesla/agent-tesla-iocs.png)

Figure 5 summarizes the indicators reviewed during the AgentTesla investigation.

![Figure 6. MalwareBazaar sample reference](../../img/agenttesla/agent-tesla-malware-bazaar.png)

Figure 6 shows external reputation context for the separately validated AgentTesla sample. It is not proof that the same file generated the historical packet capture.

![Figure 7. VirusTotal domain review](../../img/agenttesla/domain-corwin-eagles-virus-total.png)

Figure 7 shows domain reputation review for suspicious infrastructure observed in the case.

### 3. Zeek Analysis

![Figure 8. Zeek connection log](../../img/agenttesla/zeek-conn-log-agent-tesla.png)

Figure 8 shows Zeek connection evidence used to review source and destination activity.

![Figure 9. Zeek DNS log](../../img/agenttesla/zeek-dns-log-agent-tesla.png)

Figure 9 shows DNS evidence used to identify suspicious domain lookups.

![Figure 10. Zeek FTP log, part 1](../../img/agenttesla/zeek-ftp-log-01-agent-tesla.png)

Figure 10 shows FTP session evidence related to possible exfiltration behavior.

![Figure 11. Zeek FTP log, part 2](../../img/agenttesla/zeek-ftp-log-02-agent-tesla.png)

Figure 11 provides additional FTP evidence for analyst review.

![Figure 12. Zeek SSL log](../../img/agenttesla/zeek-ssl-log-agent-tesla.png)

Figure 12 shows encrypted-traffic metadata used to support network timeline review.

![Figure 13. Zeek log correlation](../../img/agenttesla/zeek-log-correlation-agent-tesla.png)

Figure 13 shows correlation across Zeek logs to connect related network events.

### 4. Splunk Analysis

![Figure 14. Splunk AgentTesla logs](../../img/agenttesla/splunk-logs-agent-tesla.png)

Figure 14 shows Splunk log review for the AgentTesla investigation.

![Figure 15. DNS beaconing in Splunk](../../img/agenttesla/dns-beaconing-splunk.png)

Figure 15 shows Splunk evidence used to review repeated DNS communication.

![Figure 16. FTP credential exfiltration search](../../img/agenttesla/ftp-credential-exfiltration-splunk.png)

Figure 16 shows Splunk hunting for FTP activity associated with possible credential exfiltration.

![Figure 17. Splunk DNS beaconing correlation search](../../img/agenttesla/splunk-dns-beaconing-correlation-search.png)

Figure 17 shows correlation logic used to connect DNS beaconing indicators with related activity.

### 5. Suricata Analysis

![Figure 18. Suricata rules](../../img/agenttesla/agent-tesla-suricata-rules.png)

Figure 18 shows custom defensive Suricata rules created from the investigation findings.

![Figure 19. Suricata test result](../../img/agenttesla/agent-tesla-suricata-test-result.png)

Figure 19 shows Suricata rule validation against the controlled investigation evidence.

![Figure 20. Suricata eve.json evidence](../../img/agenttesla/agent-tesla-suricate-eve-json.png)

Figure 20 shows structured Suricata alert output used for detection review.

![Figure 21. Suricata fast.log evidence](../../img/agenttesla/agent-tesla-suricate-fast-log.png)

Figure 21 shows Suricata fast log output for quick alert validation.

### 6. YARA Analysis

![Figure 22. YARA validation results](../../img/agenttesla/agenttesla_yara_results.png)

Figure 22 shows YARA validation results for AgentTesla-related static indicators.

### 7. Network Evidence

![Figure 23. FTP packet capture evidence](../../img/agenttesla/agent-tesla-ftp-pcap.png)

Figure 23 shows two completed FTP file transfers in the training capture. The login values and file-name identifiers are masked; the transfer responses remain visible. The uploads do not establish the files' actual contents.
