# Contributing

Thank you for reviewing the AI-Powered EKS Threat Hunting & Cloud Incident Response Platform. This repository is a cybersecurity portfolio lab. Feedback from Kubernetes practitioners, SOC analysts, cloud security engineers, and other reviewers is welcome.

## Start with the five-minute review

1. Read the [reviewer guide](docs/tester-guide.md).
2. Compare the [sample alert](ai-triage/sample-alerts/terminal-shell-t1059.json) with the [example report](docs/examples/terminal-shell-review.md).
3. Consider whether the report preserves the observed facts, identifies missing evidence, adds useful context, and recommends reasonable next steps for an authorized analyst.
4. Share feedback using the **Portfolio feedback** issue template.

The current triage helper is deterministic, rule-based Python. Model-backed enrichment is planned, and report recommendations require human review. No AWS account, credentials, Kubernetes cluster, Docker deployment, or live security testing is needed for this review.

## Reproduce the local workflow

From the repository root, use Python 3.12 and the included lab sample:

```bash
python3 ai-triage/triage.py --no-report ai-triage/sample-alerts/terminal-shell-t1059.json
```

To generate a fresh report without overwriting the repository's example reports:

```bash
python3 ai-triage/triage.py --report-dir reviewer-output ai-triage/sample-alerts/terminal-shell-t1059.json
```

The alert's command-line field is evidence to inspect, not a command to execute. Treat all alert content as untrusted data. Use only the included examples or synthetic, sanitized test data.

Run the offline reviewer regression tests:

```bash
python3 -m unittest discover -s tests -p 'test_reviewer_workflow.py' -v
```

If pytest is installed, run the full test suite:

```bash
python3 -m pytest tests -v
```

On Windows, replace `python3` with `py -3` where necessary. Do not commit generated reports, temporary output, credentials, or real operational data.

## Suggest a change

Useful contributions include:

- Clearer documentation, diagrams, and accessible examples.
- Report accuracy, formatting, evidence gaps, and analyst usability.
- Non-destructive local regression tests with synthetic or sanitized lab inputs.
- Safer defaults and explicit distinctions between alert priority, observed activity, and verified findings.

For a code or documentation contribution:

1. Fork the repository and create a focused branch.
2. Keep each change small and preserve current local review behavior.
3. Run the relevant local tests and update affected documentation.
4. Open a pull request describing the change, its purpose, tests performed, and any known limitations.

Please do not initiate cloud deployments, scan external targets, perform unauthorized security testing, or run malware. Do not change the project to execute containment or remediation actions automatically.

## Report security concerns privately

For a suspected vulnerability or sensitive disclosure, follow the instructions in [SECURITY.md](SECURITY.md) rather than opening a public issue. Never include secrets, customer information, unredacted production telemetry, or exploit details in public feedback.

Be respectful, specific, and constructive. Explain what you expected to see, what you observed, and why it matters to an analyst.
