# Cloud Incident Response

This project connects runtime detection, AI-assisted triage, investigation notes, and Markdown incident reports.

## Detection

Falco detects suspicious container behavior such as shell execution or writes to sensitive paths. GuardDuty Runtime Monitoring adds AWS-native findings for runtime activity observed in the EKS environment.

## Triage

The current rule-based triage workflow reads Falco-style JSON alerts locally, extracts context, reports candidate MITRE ATT&CK mappings from the alert tags, and produces a plain-English summary. It does not send data to a model or AWS. Model-backed enrichment is a future enhancement.

## Investigation

Analysts review the affected namespace, pod, container image, command, severity, and related AWS findings. GuardDuty findings can be used with Falco alerts to confirm whether the behavior is isolated, expected, or suspicious.

## Recommended actions

Recommended actions include validating the activity owner, preserving logs, reviewing deployment history and corroborating the alert. Any containment or recovery requires verified evidence and the authorized incident or workload owner. The tool does not execute response actions.

## Markdown incident reports

The triage script creates Markdown incident reports in `ai-triage/reports`. Reports include the incident summary, source alert priority, candidate MITRE ATT&CK technique, detection rule, affected workload context, evidence gaps, and recommended actions. Disposition remains pending human review until corroborated. The local [tester guide](tester-guide.md) demonstrates this workflow without deployment.

## AI triage workflow

```text
Falco Alert or GuardDuty Finding
-> Review Runtime Context
-> Run AI Triage
-> Investigate Workload and AWS Evidence
-> Document Recommended Actions
-> Save Markdown Incident Report
```
