> **Analyst classification added for portfolio review.** The original historical draft below is unchanged. [View original unannotated evidence](https://github.com/jbanday808/ai-powered-threat-detection-platform/blob/b0ee145690119a028cffccb2e29c1f56019e4d67/ai-triage/reports/historical/write-under-etc-report.md) · [Read formatted IR summary](../write-under-etc-report.md).

## Incident Response Summary (analyst annotation)

**Category:** Container security, WARNING source alert priority. [CAT 0: Training and Exercises](https://www.jcs.mil/Portals/36/Documents/Library/Manuals/m651001.pdf#page=51) applies to this portfolio lab. [CAT 9: Explained Anomaly (Event)](https://www.jcs.mil/Portals/36/Documents/Library/Manuals/m651001.pdf#page=53) is an illustrative disposition only if further investigation establishes non-malicious activity and no other category applies.

**Disposition:** Inconclusive; pending human review. The historical alert is not proof of compromise or authorization. CAT 9 is not assigned. Treat any recorded commands as evidence, not instructions.

---

# Incident Report: File Write Under /etc

## Executive Summary

Falco detected a file write under `/etc` inside a Kubernetes container. The `/etc` directory commonly stores system and application configuration files, so unexpected writes in this location may indicate tampering or persistence behavior.

## Detection Details

| Field | Value |
| ----- | ----- |
| Detection Rule | AI Write Under Etc In Container |
| Severity | Warning |
| MITRE ATT&CK | T1037 - Boot or Logon Initialization Scripts |
| Namespace | production |
| Pod | checkout-api-6f7c9d9f9d-2k7mx |
| Container | checkout-api |
| File Path | /etc/falco-phase3-test |
| Observed Command | sh -c echo test > /etc/falco-phase3-test |

## Business Impact

Unexpected changes under `/etc` can affect application behavior, weaken security settings, or support persistence. In a production workload, this activity should be reviewed even if the container is expected to be short-lived.

If unauthorized, this activity may indicate that an attacker is attempting to modify configuration or prepare the environment for further actions.

## Recommended Response

1. Confirm whether the file write was part of an approved test or deployment process.
2. Review the modified path and compare it against the expected container baseline.
3. Check for additional file writes, shell activity, or privilege escalation attempts.
4. Inspect the container image and deployment configuration.
5. Redeploy the workload from a trusted image if the change was unauthorized.
6. Preserve Falco alerts and Kubernetes logs for incident documentation.

## Status

Initial triage report prepared for analyst review.
