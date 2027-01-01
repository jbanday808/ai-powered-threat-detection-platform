# Safety Notice

This AgentTesla case study is for authorized defensive malware analysis, detection engineering, training, and incident response documentation. It is not an instruction to execute malware or reproduce an attack.

## Safe evidence handling

| Keep private | Safe to publish |
|---|---|
| Original packet captures, email, malware samples, raw logs, and private evidence exports | Sanitized screenshots, defensive indicators, detection rules, and reports |
| Credentials, tokens, private keys, usernames, hostnames, and customer or internal identifiers | Redacted evidence that preserves the relevant security finding |
| Direct malware download locations and execution instructions | High-level threat descriptions and analyst response recommendations |

## Review checklist

1. Review the [incident response summary](../reports/incident-report.md) and [sanitized evidence](../evidence.md). No malware download or execution is required.
2. Record only what the evidence supports. A detection or suspicious file name is not proof of credential theft or compromise.
3. Preserve originals in approved private storage. Mask identifiers, credentials and sensitive URLs in the public copy; retain useful evidence such as timestamps and alert context.
4. Check screenshots, text and Git changes for sensitive material before publishing. Never commit live malware or private evidence.
5. If historical Git commits, tags or release archives contain exposed information, notify the authorized owner privately and plan any required credential rotation or history remediation. Do not assume a replacement on `main` removes earlier copies.

## Authorized lab boundaries

Separate any malware-analysis work from personal, workplace and production environments. Use only authorized isolated training systems, no personal accounts or shared folders, and follow the organization's evidence-handling and incident response policies.

## Defensive use

- Review network observations, threat indicators, and defensive detections.
- Map only supported behaviors to candidate MITRE ATT&CK techniques.
- Document the 5 Ws, evidence limitations, disposition and recommended human-reviewed response.

For private security issues, follow the project's [security reporting policy](../../../SECURITY.md). Do not post secrets or unredacted evidence in public issues.
