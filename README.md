# AI-Powered EKS Threat Hunting & Cloud Incident Response Platform

**James Banday · Cybersecurity portfolio · [Stable release v0.1.0](https://github.com/jbanday808/ai-powered-threat-detection-platform/releases/tag/v0.1.0)**

A cloud-security training project that demonstrates how security teams can monitor container workloads, investigate suspicious activity, organize evidence and prepare incident response reports.

Amazon Elastic Kubernetes Service (EKS) manages applications packaged in containers. The project documents a historical EKS lab and provides an independently reviewable offline workflow.

**Current implementation:** Falco-style alerts → local rule-based Python triage → human-reviewed incident report. AI model-backed enrichment is planned, not yet implemented. The platform does not perform automated containment or recovery.

## Start Here — Five Minutes, No AWS Required

1. Open the [example security alert](ai-triage/sample-alerts/terminal-shell-t1059.json).
2. Read the [incident response summary](docs/examples/terminal-shell-review.md) and compare it with the [original generated output](docs/examples/terminal-shell-generated-output.md).
3. Watch the demo below or follow the [five-minute reviewer guide](docs/tester-guide.md) to reproduce the workflow locally.

No AWS account, cloud credentials, deployment, Kubernetes cluster or external model API is needed.

![60-second offline demonstration: sample alert to incident report](img/aiagent/eks-reviewer-demo.gif)

**[Complete step-by-step portfolio guide](docs/portfolio-guide.md)** · [Share sanitized feedback](.github/ISSUE_TEMPLATE/portfolio-feedback.md)

## Architecture

![Architecture: historical cloud lab, local reviewer workflow and planned model enrichment](img/aiagent/eks-architecture-v3.svg)

| Workflow | What it demonstrates |
| --- | --- |
| **Offline review** | Read a sample alert, generate a draft, compare evidence and decide what needs further investigation. |
| **Historical cloud lab** | Validate code and images, use approved cloud release steps, and monitor container workloads. |
| **Planned enhancement** | Model-backed alert enrichment, subject to evidence validation and analyst review. |

[Architecture details and historical validation evidence](docs/architecture.md)

## What This Portfolio Demonstrates

| Capability | Why it matters |
| --- | --- |
| Infrastructure as code (Terraform) | Defines the cloud network and workload foundation consistently. |
| Secure software delivery (GitHub Actions, OIDC, Docker, CodeQL, Trivy) | Checks code, dependencies and container images before an approved release. |
| Runtime monitoring (Falco, AWS GuardDuty) | Provides signals of unusual container activity for investigation. |
| Alert triage (Python) | Organizes available evidence and explains what remains unknown. |
| Threat mapping (MITRE ATT&CK) | Describes candidate behaviors without claiming an attacker or compromise. |
| Incident response | Documents CAT classifications, the 5 Ws, evidence, limitations, disposition and handoff. |

[Security automation](docs/devsecops-security-automation.md) · [Cloud incident response](docs/cloud-incident-response.md) · [Terraform and EKS](terraform/README.md)

## Verified Portfolio Results

| Evidence or result | Count / status |
| --- | --- |
| Automated workflows | 5 |
| Stable release local regression tests | 11 |
| Offline evaluation scenarios | 3 passed |
| Original sample alerts | 3 |
| Primary alert IR summaries | 8 |
| Historical alert summaries | 8 linked drafts, not separate incidents |
| Malware case-study IR summaries | 6 |
| Additional IR examples | 2 (container shell and planned Storm-3429 EKS hunt) |
| AgentTesla evidence figures | 23 reviewed; 20 redacted |

CI Validation, CodeQL, Security Scanning and container build/scan passed for [the validated documentation commit](https://github.com/jbanday808/ai-powered-threat-detection-platform/commit/8298b0c40af48d8c49d028a19cea1e6ae8f4f0ad); publishing to AWS was skipped. [GitHub Actions](https://github.com/jbanday808/ai-powered-threat-detection-platform/actions).

These metrics describe completed portfolio work and test evidence, not production detection accuracy. The stable release is unchanged; [triage refinements in PR #4](https://github.com/jbanday808/ai-powered-threat-detection-platform/pull/4) are under review and not merged.

## Detection Evaluation

| Scenario | Expected outcome |
| --- | --- |
| Expected maintenance | Verify who authorized the activity. |
| Suspicious activity | Corroborate the alert before classifying it as an incident. |
| Missing context | Mark evidence gaps instead of inventing findings. |

[Evaluation results and reproduction steps](docs/detection-evaluation-matrix.md)

**Evidence standard:** A generated report and its source alert describe the same record, not independent proof. The shell example documents two conflicting source timestamps; the actual event time requires validation.

## Current Threat Hunt: Storm-3429 (Kubernetes Extension)

| Phase | Status |
| --- | --- |
| [Microsoft cloud identity hunt](https://github.com/jbanday808/apt-threat-hunting-public/blob/main/incident-response/storm-3429/incident-report.md) | Completed December 24, 2026. Zero matches for 26 published IP indicators across 17,023 Microsoft Graph records; overall inconclusive due to telemetry gaps. |
| [EKS runtime follow-on](docs/threat-hunts/storm-3429-eks.md) | Procedure prepared December 31, 2026. Hunt not yet conducted. |

[Microsoft's Storm-3429 report](https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/) documented AKS credential retrieval, not confirmed container-shell activity. The EKS follow-on tests a hypothesis rather than claiming an observed campaign compromise.

## Case Studies

Each case includes a TheHive-style incident response summary, CAT classification, the 5 Ws, an evidence and limitations table, disposition and next action. These are documented training investigations.

| Investigation | Focus | Incident report |
| --- | --- | --- |
| [AgentTesla](case-studies/agenttesla/) | Network evidence, possible credential exposure | [IR summary](case-studies/agenttesla/reports/incident-report.md) |
| [Remcos RAT](case-studies/remcos/) | Sample identification and threat intelligence | [IR summary](case-studies/remcos/reports/incident-report.md) |
| [Remcos HTA](case-studies/remcos-hta-cyberchef/) | Script analysis and remediation evidence | [IR summary](case-studies/remcos-hta-cyberchef/reports/incident-report.md) |
| [Lumma Stealer](case-studies/lumma-stealer/) | Credential-theft malware research | [IR summary](case-studies/lumma-stealer/reports/incident-report.md) |
| [GootLoader](case-studies/gootloader/) | Static and controlled dynamic analysis | [IR summary](case-studies/gootloader/reports/incident-report.md) |
| [Turla Neuron](case-studies/turla-neuron/) | Service behavior and cleanup validation | [IR summary](case-studies/turla-neuron/reports/incident-report.md) |

[Case-study index](case-studies/README.md) · [Eight primary alert reports](ai-triage/reports/README.md) · [Historical evidence](ai-triage/reports/historical/README.md)

## Repository Guide

| Folder | Purpose |
| --- | --- |
| [.github](.github/README.md) | Automated validation and feedback. |
| [ai-triage](ai-triage/README.md), [evaluation](evaluation/README.md), [tests](tests/README.md) | Offline triage, scenarios and regression tests. |
| [case-studies](case-studies/README.md), [img](img/README.md) | Investigation reports and visual evidence. |
| [docs](docs/README.md), [src](src/README.md) | Reviewer guides, architecture and research background. |
| [falco](falco/README.md), [k8s](k8s/README.md), [terraform](terraform/README.md) | Historical runtime monitoring, application and cloud configuration. |
| [scripts](scripts/README.md) | Historical lab automation references. |

[Detailed component guide](docs/component-guide.md) · [Complete nested-folder guide](docs/subfolder-guide.md)

## Safety and Feedback

Use sanitized training data only. Preserve original evidence; never execute commands recorded inside alerts. Cloud release, infrastructure changes and response actions require separate authorization.

[Contributing guide](CONTRIBUTING.md) · [Portfolio feedback](.github/ISSUE_TEMPLATE/portfolio-feedback.md) · [Security policy](SECURITY.md) · [Changelog](CHANGELOG.md)

## Author

**James Banday** — Threat Hunting | Cyber Intrusion Analysis | Cloud Security | Kubernetes | DevSecOps | Incident Response

[GitHub](https://github.com/jbanday808) · [LinkedIn](https://www.linkedin.com/in/james-allen-morta-banday-62a391128/)
