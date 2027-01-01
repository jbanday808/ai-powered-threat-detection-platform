# AI-Powered EKS Threat Hunting & Cloud Incident Response Platform

## Executive Summary

**Author:** James Banday · **Status:** Completed cloud portfolio lab; ongoing threat-hunt research · [Stable release v0.1.0](https://github.com/jbanday808/ai-powered-threat-detection-platform/releases/tag/v0.1.0)

**What it does:** Documents how to deliver, monitor and investigate applications running in Amazon Elastic Kubernetes Service (EKS). EKS manages applications packaged in containers.

**Why it matters:** Security teams can identify suspicious behavior, organize evidence and make informed response decisions.

The current local triage engine uses rule-based Python. AI model enrichment is planned; reports require human review.

**[Complete step-by-step portfolio guide](docs/portfolio-guide.md)** | [Architecture](docs/architecture.md) | [Threat hunt procedure](docs/threat-hunts/storm-3429-eks.md)

## Try It in Five Minutes (No AWS Required)

1. Read the [sample security alert](ai-triage/sample-alerts/terminal-shell-t1059.json).
2. Compare it with the [example incident response summary](docs/examples/terminal-shell-review.md), the [current generated report](docs/examples/terminal-shell-current-report.md), and the [original generated report](docs/examples/terminal-shell-generated-report.md).
3. Watch the demo or reproduce the report using the [reviewer guide](docs/tester-guide.md).

From a local checkout with Python 3.12:

```bash
python3 ai-triage/triage.py --no-report ai-triage/sample-alerts/terminal-shell-t1059.json
```

The local workflow reads JSON and prints a reviewable analysis; no AWS account, cloud deployment, credentials, Kubernetes cluster or external model API is required. Reports are drafts for human review, not confirmation of compromise or automated remediation.

### 60-second offline demo

![A local sample alert becomes a draft incident report](img/aiagent/eks-reviewer-demo.gif)

## Measurable Results

| Portfolio evidence | Count |
| --- | ---: |
| [GitHub Actions workflows](.github/workflows/) | 5 |
| [Automated tests in v0.1.0](tests/) | 11 |
| [Automated tests including unreleased evidence formatting checks](tests/) | 14 |
| [Sample alerts](ai-triage/sample-alerts/) | 3 |
| [Historical alert IR summaries](ai-triage/reports/) | 8 |
| [Case-study IR summaries](case-studies/README.md) | 6 |
| [Malware investigation case studies](#case-studies) | 6 |

These figures describe lab artifacts, not confirmed production incidents or detection accuracy.

## Detection Evaluation Matrix

| Scenario | Expected analyst review |
| --- | --- |
| Expected maintenance | Verify who approved the activity. |
| Suspicious activity | Investigate and corroborate the alert. |
| Incomplete evidence | Identify gaps and avoid unsupported conclusions. |

All three evaluation checks passed on the documented offline test date. [Results and reproduction steps](docs/detection-evaluation-matrix.md).

## Architecture Diagrams

![Current architecture: cloud lab, offline review and planned model integration](img/aiagent/eks-architecture-v3.svg)

[Detailed historical diagram and architecture explanation](docs/architecture.md).

## Architecture Workflow

**Cloud lab:** Validate code and images → publish and deploy with approval → monitor runtime activity.

**Offline review:** Read an alert → generate a draft report → verify evidence → make an analyst decision.

[Detailed workflow and validation guide](docs/portfolio-guide.md#5-understand-the-architecture-and-safeguards).

## Security Outcomes

| Capability | Benefit |
| --- | --- |
| Code and container scanning | Identifies known software risks before release. |
| Runtime monitoring | Flags unusual container behavior. |
| Alert triage | Organizes evidence for analyst review. |
| Threat mapping | Describes candidate behaviors using MITRE ATT&CK. |

[Incident response process and safeguards](docs/cloud-incident-response.md).

## Current Threat Hunt: Storm-3429 (Kubernetes Extension)

**Objective:** Investigate potentially unauthorized command activity inside an EKS container.

| Phase | Status |
| --- | --- |
| [1. Microsoft cloud identity hunt](https://github.com/jbanday808/apt-threat-hunting-public/tree/main/threat-hunt/storm-3429) | Completed Dec 24, 2026; inconclusive (0 exact matches across 17,023 Graph records). |
| 2. Amazon EKS runtime hunt | Planned; no findings yet. |

[Microsoft reported](https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/) theft of AKS administrator credentials, not confirmed container shell execution. The EKS exercise investigates a possible follow-on behavior in an authorized lab.

**[Complete Storm-3429 step-by-step analyst guide](docs/threat-hunts/storm-3429-eks.md)**

## Case Studies

| Investigation | Focus |
| --- | --- |
| [Remcos RAT](case-studies/remcos/) | Malware analysis, Splunk and detection engineering |
| [Agent Tesla](case-studies/agenttesla/) | Network analysis, Zeek, Suricata, YARA and Splunk |
| [Gootloader](case-studies/gootloader/) | Malware investigation |
| [Lumma Stealer](case-studies/lumma-stealer/) | Malware investigation |
| [Remcos HTA](case-studies/remcos-hta-cyberchef/) | Script analysis |
| [Turla Neuron](case-studies/turla-neuron/) | Malware investigation |

Each case is documented as research or lab evidence. [Case-study review guide](docs/portfolio-guide.md#8-review-portfolio-case-studies).

## Technology Stack

| Technology | Purpose |
| --- | --- |
| Amazon EKS, ECR, Terraform | Manage cloud infrastructure and container delivery. |
| GitHub Actions, OIDC, Docker | Automate secure software delivery. |
| CodeQL, Trivy, SBOM | Review software and container risks and components. |
| Falco, GuardDuty | Monitor container activity and suspicious behavior. |
| Python, MITRE ATT&CK | Organize alert evidence and describe possible threat behavior. |

[Technology and architecture details](docs/architecture.md#technology-stack).

## Key Capabilities

- Automated validation and security scans.
- Approved cloud publishing and deployment.
- Runtime threat monitoring.
- Rule-based alert triage and draft incident reports.

[Security automation](docs/devsecops-security-automation.md) · [Supply chain security](docs/software-supply-chain-security.md) · [Container security](docs/container-security.md).

## Validation Highlights

Historical lab evidence documents EKS deployment, GitHub automation, GuardDuty agent health, Falco alerts and report generation. These screenshots are not proof of a currently running cluster.

[View validation screenshots and reviewer steps](docs/portfolio-guide.md#6-review-secure-delivery-and-historical-cloud-evidence).

## Documentation

| Guide | Start here for |
| --- | --- |
| [Complete portfolio guide](docs/portfolio-guide.md) | A guided review from setup through investigation and feedback |
| [Five-minute reviewer guide](docs/tester-guide.md) | Local alert-to-report reproduction |
| [Incident response summaries](docs/cloud-incident-response.md) | The 5 Ws, evidence, timeline and next action |
| [Storm-3429 EKS threat hunt](docs/threat-hunts/storm-3429-eks.md) | Detailed evidence collection, analysis and reporting |
| [Detection evaluation matrix](docs/detection-evaluation-matrix.md) | Test scenarios and reproduction |
| [Architecture](docs/architecture.md) | Diagrams, tools and historical validation |
| [Cloud incident response](docs/cloud-incident-response.md) | Investigation and response decisions |
| [DevSecOps automation](docs/devsecops-security-automation.md) | Validation, secure authentication and gated releases |
| [Software supply chain](docs/software-supply-chain-security.md) | Component inventory and security scanning |
| [Container security](docs/container-security.md) | Image validation and runtime monitoring |
| [GuardDuty security agent](docs/aws-security-agent.md) | AWS-native monitoring |
| [Cloud environment rebuild](docs/rebuild-aws-environment.md) | Separate authorized lab-owner reference |

## Repository Structure

| Folder | Purpose |
| --- | --- |
| [.github](.github/README.md) | Automated checks and feedback |
| [ai-triage](ai-triage/README.md) | Alert summaries and reports |
| [case-studies](case-studies/README.md) | Investigation write-ups |
| [docs](docs/README.md) | Complete procedures and guides |
| [evaluation](evaluation/README.md) | Controlled evidence scenarios |
| [falco](falco/README.md) | Runtime detection settings |
| [img](img/README.md) | Diagrams and historical evidence |
| [k8s](k8s/README.md) | Kubernetes workload configuration |
| [scripts](scripts/README.md) | Historical lab automation references |
| [src](src/README.md) | Architecture background and lessons |
| [terraform](terraform/README.md) | Cloud infrastructure configuration |
| [tests](tests/README.md) | Automated validation |

[Detailed component guide](docs/component-guide.md) · [Complete nested folder index and review steps](docs/subfolder-guide.md).

## References

Official campaign source: [Microsoft Security Blog — Storm-3429](https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/). Additional source and tool references are listed in the applicable [analyst guide](docs/threat-hunts/storm-3429-eks.md) and [architecture documentation](docs/architecture.md).

## Contributing and security

[Contributing guide](CONTRIBUTING.md) · [Feedback template](.github/ISSUE_TEMPLATE/portfolio-feedback.md) · [Security policy](SECURITY.md) · [Changelog](CHANGELOG.md).

Use sanitized examples only. No cloud deployment or response action is required for portfolio review.

## Author

**James Banday** — Threat Hunter | Cyber Intrusion Analyst | Cloud Security | Kubernetes | DevSecOps | Incident Response

[GitHub](https://github.com/jbanday808) · [LinkedIn](https://www.linkedin.com/in/james-allen-morta-banday-62a391128/)
