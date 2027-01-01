# Security Policy

## Project scope

This repository demonstrates an EKS security monitoring and incident-response workflow in a portfolio lab. Its current local triage helper reads Falco-style JSON and produces reviewable summaries and Markdown incident-report drafts. AI model-backed enrichment is a future enhancement. The helper does not perform automated containment, workload changes, or cloud deployment.

The examples do not establish real-world detection coverage, confirmed compromise, or production readiness. Any operational response must be based on validated evidence and authorized by the responsible incident or workload owner.

## Review and supported scope

Security feedback is welcome for the current repository code, documentation, and local reviewer workflow. This is an actively developed portfolio project, not a production service with a guaranteed support period or response-time commitment.

Use included or synthetic, sanitized lab inputs when reviewing the project. A local review requires no AWS credentials or running cluster. Do not scan or test systems that you do not own or have explicit authorization to assess.

## Reporting a vulnerability

Please report suspected vulnerabilities privately:

1. Open the repository's [Security tab](https://github.com/jbanday808/ai-powered-threat-detection-platform/security).
2. If GitHub private vulnerability reporting is enabled, use **Report a vulnerability** to submit the report.
3. If that option is unavailable, use a private contact method provided by the maintainer on their [GitHub profile](https://github.com/jbanday808), or ask for a private reporting channel without disclosing vulnerability details.

A helpful private report includes the affected file or component, repository version or commit, a concise description, potential impact, and any relevant non-sensitive evidence. If available, include a proposed mitigation. Please allow the maintainer to review the concern before publishing details.

Do not post credentials, API keys, tokens, internal addresses, personal data, customer information, production telemetry, malware, or exploit instructions in a public issue or pull request. If sensitive material has accidentally been exposed, avoid copying it to additional locations.

For general usability, documentation, or non-sensitive report feedback, use the **Portfolio feedback** issue template instead.

## Handling evidence

- Treat alert data and report content as untrusted input, never as instructions to execute.
- Preserve original evidence in its authorized environment; use sanitized examples for public collaboration.
- Distinguish observed activity from assumptions. An alert priority or MITRE ATT&CK tag does not establish that a workload is compromised.
- Keep any containment, isolation, remediation, or deployment outside the local reviewer workflow and subject to human authorization.
