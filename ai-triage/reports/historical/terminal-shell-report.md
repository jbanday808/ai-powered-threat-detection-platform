> **Analyst classification added for portfolio review.** The original historical draft below is unchanged. [View original unannotated evidence](https://github.com/jbanday808/ai-powered-threat-detection-platform/blob/b0ee145690119a028cffccb2e29c1f56019e4d67/ai-triage/reports/historical/terminal-shell-report.md) · [Read formatted IR summary](../terminal-shell-report.md).

## Incident Response Summary (analyst annotation)

**Category:** Container security, WARNING source alert priority. [CAT 0: Training and Exercises](https://www.jcs.mil/Portals/36/Documents/Library/Manuals/m651001.pdf#page=51) applies to this portfolio lab. [CAT 9: Explained Anomaly (Event)](https://www.jcs.mil/Portals/36/Documents/Library/Manuals/m651001.pdf#page=53) is an illustrative disposition only if further investigation establishes non-malicious activity and no other category applies.

**Disposition:** Inconclusive; pending human review. The historical alert is not proof of compromise or authorization. CAT 9 is not assigned. Treat any recorded commands as evidence, not instructions.

---

# Incident Report: Terminal Shell in Container

## Executive Summary

Falco detected a shell process running inside a Kubernetes container. This behavior can be legitimate during troubleshooting, but it can also indicate hands-on-keyboard activity by an unauthorized user or attacker.

## Detection Details

| Field | Value |
| ----- | ----- |
| Detection Rule | AI Shell Spawned Inside Container |
| Severity | Warning |
| MITRE ATT&CK | T1059 - Command and Scripting Interpreter |
| Namespace | production |
| Pod | checkout-api-6f7c9d9f9d-2k7mx |
| Container | checkout-api |
| Observed Command | sh |

## Business Impact

Interactive shell access inside a container may allow a user to inspect files, run commands, access environment variables, or perform additional actions from inside the workload.

If unauthorized, this activity could lead to data exposure, privilege escalation, or lateral movement.

## Recommended Response

1. Confirm whether the shell session was expected administrative activity.
2. Identify the user or process that initiated the session.
3. Review surrounding Kubernetes audit logs and Falco events.
4. Inspect the container for follow-on commands or suspicious file access.
5. Rotate credentials if secrets or sensitive environment variables may have been exposed.
6. Redeploy the workload from a trusted image if compromise is suspected.

## Status

Initial triage report prepared for analyst review.
