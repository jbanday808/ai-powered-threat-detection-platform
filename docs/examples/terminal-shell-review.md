> **Portfolio lab example.** Generated from the included sample alert using the local triage helper. This is a draft for human review, not a confirmed incident. [Source alert](../../ai-triage/sample-alerts/terminal-shell-t1059.json).

# Incident Report

## Incident Summary

WARNING alert from rule 'AI Shell Spawned Inside Container' in pod 'checkout\-api\-6f7c9d9f9d\-2k7mx' within namespace 'production'\. Observed command: sh\. Candidate MITRE ATT&amp;CK technique from alert tags: T1059\.

## Severity

WARNING (source alert priority; not a confirmed incident severity)

## MITRE ATT&CK Technique

T1059 - Command and Scripting Interpreter (candidate mapping from the alert)

## Detection Rule

AI Shell Spawned Inside Container

## Namespace

production

## Pod

checkout\-api\-6f7c9d9f9d\-2k7mx

## Command Observed

```text
sh
```

## Evidence Context

- Alert ID: falco\-alert\-terminal\-shell\-t1059
- Event time: 2026\-06\-17T15:10:22Z
- Source: syscall
- Container: checkout\-api
- Image repository: example/checkout\-api
- Image tag: 1\.4\.2
- Reported process user: root
- Parent process: containerd\-shim
- Observed file path: Not provided

## Risk Assessment

WARNING alert priority: shell or exec activity inside a container may indicate hands\-on\-keyboard access, troubleshooting activity, or unauthorized command execution\.

## Evidence Gaps and Disposition

- Disposition: Pending analyst review; this record alone does not establish compromise.
- Confirm the activity owner and whether a change or maintenance window explains it.
- Correlate independent telemetry and document unavailable evidence; do not infer missing facts.
- No containment, restart, or deployment has been performed by this script.

## Recommended Actions

- Review the affected pod, namespace, container image, and user context.
- Validate whether the activity was expected administrative behavior.
- Preserve relevant logs and alert details for investigation.
- Identify who initiated the shell or exec session.
- Check for follow-on commands, privilege escalation, or lateral movement.
- If unauthorized activity is confirmed, escalate containment options to the authorized incident owner.
