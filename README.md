# AI-Powered EKS Threat Hunting & Cloud Incident Response Platform

**James Banday | Cybersecurity portfolio | [v0.1.0 stable release](https://github.com/jbanday808/ai-powered-threat-detection-platform/releases/tag/v0.1.0)**

A defensive training project that documents cloud security monitoring, threat hunting, evidence review and incident response in Amazon EKS (managed Kubernetes).

**Current:** Rule-based Python triage and human-reviewed incident reports. **Planned:** AI model-backed enrichment. No automated containment or recovery.

## Start Here — Five Minutes, No AWS Required

1. Open the [sample alert](ai-triage/sample-alerts/terminal-shell-t1059.json).
2. Compare the [incident response summary](docs/examples/terminal-shell-review.md) with the [refined generated draft](docs/examples/terminal-shell-current-report.md) and [original generated output](docs/examples/terminal-shell-generated-output.md).
3. Follow the [five-minute reviewer guide](docs/tester-guide.md).

![60-second offline alert-to-report demo](img/aiagent/eks-reviewer-demo.gif)

**[Complete, step-by-step portfolio and analyst guide](docs/portfolio-guide.md)**

## Architecture

![Historical EKS lab, current offline review and planned AI integration](img/aiagent/eks-architecture-v3.svg)

**Workflow:** Collect alerts → review evidence → prepare a draft IR report → human investigation and decision.

[Detailed architecture and historical evidence](docs/architecture.md) · [Security automation](docs/devsecops-security-automation.md) · [Terraform and EKS](terraform/README.md)

## Verified Results

| Portfolio evidence | Result |
| --- | --- |
| Stable release | 11 automated tests |
| Current triage and evidence regression checks | 25 (11 existing + 14 additional) |
| Offline evaluation | 3 scenarios passed |
| Incident response summaries | 24 documented training summaries, including 8 historical drafts and a planned hunt |
| Malware case studies | 6 |
| AgentTesla evidence | 23 figures reviewed; 20 redacted |
| GitHub validation | 4 checks passed on the [validated commit](https://github.com/jbanday808/ai-powered-threat-detection-platform/commit/8298b0c40af48d8c49d028a19cea1e6ae8f4f0ad); AWS publication skipped |

[Detection evaluation and reproduction](docs/detection-evaluation-matrix.md) · [GitHub Actions](https://github.com/jbanday808/ai-powered-threat-detection-platform/actions) · [Triage improvements under review](https://github.com/jbanday808/ai-powered-threat-detection-platform/pull/4)

These results document training and reporting behavior, not real-world detection accuracy or confirmed production incidents.

## Current Threat Hunt: Storm-3429 (Kubernetes Extension)

- **Completed:** [Microsoft cloud identity hunt](https://github.com/jbanday808/apt-threat-hunting-public/blob/main/incident-response/storm-3429/incident-report.md), Dec 24, 2026. Zero matches for 26 published IP indicators across 17,023 Graph records; assessment inconclusive due to evidence gaps.
- **Planned:** [EKS follow-on hunt — complete step-by-step guide](docs/threat-hunts/storm-3429-eks.md). No EKS findings confirmed.

[Microsoft threat intelligence](https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/) documents AKS credential retrieval, not confirmed container shell activity.

## Case Studies

| Investigation | Incident response summary |
|---|---|
| AgentTesla | [Network traffic and possible data exposure](case-studies/agenttesla/reports/incident-report.md) |
| Remcos RAT | [Malware identification and threat intelligence](case-studies/remcos/reports/incident-report.md) |
| Remcos HTA | [Script analysis and remediation](case-studies/remcos-hta-cyberchef/reports/incident-report.md) |
| Lumma Stealer | [Credential-theft malware research](case-studies/lumma-stealer/reports/incident-report.md) |
| GootLoader | [Controlled malware analysis](case-studies/gootloader/reports/incident-report.md) |
| Turla Neuron | [Service behavior and cleanup](case-studies/turla-neuron/reports/incident-report.md) |

[All case studies](case-studies/README.md) · [Alert IR reports](ai-triage/reports/README.md) · [Historical report evidence](ai-triage/reports/historical/README.md)

## Documentation

| Guide | Purpose |
|---|---|
| [Complete portfolio guide](docs/portfolio-guide.md) | Step-by-step reviewer and analyst workflow |
| [Incident response guide](docs/cloud-incident-response.md) | CAT classification, 5 Ws, evidence and response |
| [Runtime detection guide](docs/falco-runtime-detection.md) | Understand monitoring and existing alerts |
| [Detection evaluation matrix](docs/detection-evaluation-matrix.md) | Reproduce offline checks |
| [Repository component and folder guide](docs/component-guide.md) | Navigate the project |

[Full documentation index](docs/README.md) · [Complete nested-folder guide](docs/subfolder-guide.md)

## Safety and Feedback

Review sanitized evidence only. No AWS deployment, malware execution or cloud response action is necessary. Alerts and derived reports do not independently confirm compromise.

[Feedback template](.github/ISSUE_TEMPLATE/portfolio-feedback.md) · [Contributing](CONTRIBUTING.md) · [Security policy](SECURITY.md) · [Changelog](CHANGELOG.md)

**James Banday** — Detection Engineer | Senior SOC Analyst | Threat Hunter | Incident Response Analyst | Cloud Security | Reverse Engineer  
[GitHub](https://github.com/jbanday808) · [LinkedIn](https://www.linkedin.com/in/james-allen-morta-banday-62a391128/)
