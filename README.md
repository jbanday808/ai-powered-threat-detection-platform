# AI-Powered EKS Threat Hunting & Cloud Incident Response Platform

## Executive Summary

**Author:** James Banday · **Project period:** June–July 2026 · **Status:** Completed portfolio lab

**What I built:** A cloud security portfolio lab that documents secure delivery and EKS runtime detection, with a reproducible local alert-to-report workflow for analyst review.

**Why it matters:** Security teams can review threats earlier, reduce repetitive investigation work, and give engineers clear evidence when a problem needs attention.

**What is Amazon EKS?** Amazon Elastic Kubernetes Service (EKS) manages applications packaged in containers. Think of containers as standardized boxes that carry everything an application needs to run.

**How it works:** Check the software → build and scan its container → deploy it to the cloud → monitor activity → review alerts and document findings.

## Try It in Five Minutes (No AWS Required)

Review a lab alert and generated incident report before considering any cloud deployment.

- [Five-minute reviewer guide](docs/tester-guide.md): review an example, reproduce the report locally, and share practical feedback.
- [Sample alert](ai-triage/sample-alerts/terminal-shell-t1059.json): inspect the provided lab evidence.
- [Current example report](docs/examples/terminal-shell-review.md): see the analyst-facing output in your browser, with [historical reports](ai-triage/reports/) retained separately.

From a local checkout with Python 3.12:

```bash
python3 ai-triage/triage.py --no-report ai-triage/sample-alerts/terminal-shell-t1059.json
```

The local workflow reads JSON and prints a reviewable analysis; no AWS account, credentials, Kubernetes cluster or external model API is required. **Current version:** deterministic rule-based triage; model-backed enrichment is a future enhancement. Reports are drafts for human review, not confirmation of compromise or automated remediation.

## Measurable Results

| Metric | Result |
|---|---:|
| [Automated GitHub Actions workflows](.github/workflows/) | 5 |
| [Automated tests](tests/) | 11 (3 original + 5 reviewer workflow checks + 3 evaluation checks) |
| [Sample security alerts](ai-triage/sample-alerts/) | 3 |
| [Incident-report examples](ai-triage/reports/) | 8 |
| [Malware investigation case studies](case-studies/) | 6 |

**Current workflow:** Routine updates run build and security checks without AWS access. Publishing and deployment are initiated manually when the cloud environment is ready. See [workflow and troubleshooting](docs/devsecops-security-automation.md).

**Validation:** The project documents a successful lab deployment, runtime monitoring and automated report generation. These numbers describe portfolio artifacts, not eight production incidents or a measured reduction in response time.

**Start here:** [Five-minute guide](docs/tester-guide.md) · [Evaluation matrix](docs/detection-evaluation-matrix.md) · [Architecture](#architecture-diagrams) · [Validation evidence](#validation-highlights) · [Documentation](#documentation)

### 60-second offline demo

![60-second demo of a local sample alert becoming a draft report](img/aiagent/eks-reviewer-demo.gif)

The silent walkthrough was rendered from a successful local run using the included lab fixture. No model API, credentials, or cloud deployment are required.

## Detection Evaluation Matrix

The local evaluation covers three evidence-review scenarios: expected maintenance, suspicious activity and incomplete context. All three scenario checks passed offline on the documented test date. This validates the reporting contract, not real-world detection accuracy or model performance.

[View the evaluation matrix, test results and reproducible steps](docs/detection-evaluation-matrix.md).

## Architecture Diagrams

### Figure 1

![Figure 1. Current local reviewer path, historical cloud lab and planned model enrichment](img/aiagent/eks-architecture-v3.svg)

Figure 1. Documented cloud lab vs. current offline reviewer path; model-backed enrichment is planned and any operational response remains human-authorized. [Previous diagram](img/aiagent/ai-eks-threat-hunting-platform-diagram-v2.png) retained for reference.

### Figure 2

![Figure 2. Detailed DevSecOps Architecture](img/aiagent/ai-eks-threat-hunting-platform-detailed-diagram.png)

Figure 2. Historical detailed DevSecOps lab architecture; for current behavior and the manual cloud-release boundary, see Figure 1.

## Architecture Workflow

**Documented cloud lab (manual release):**
```text
Git push → GitHub Actions → validation and security scans → local image build
→ manual approved publish via OIDC/ECR → approved EKS deployment
→ runtime monitoring (Falco and GuardDuty)
```

**Reproducible reviewer workflow (implemented today):**
```text
Local sample JSON → deterministic Python triage → draft report
→ analyst verifies evidence and decides on next actions
```

No model runs or cloud changes happen during the offline review.

## Security Outcomes

| What the project demonstrates | Why it matters |
|---|---|
| Automated software checks and container scanning | Finds known security issues before release. |
| Cloud and container monitoring | Helps analysts notice suspicious activity while applications run. |
| Alert triage and incident reports | Converts alerts into evidence that an analyst can review. |
| Threat behavior mapping | Uses the MITRE ATT&CK framework to explain known attacker behaviors. |

### Security Frameworks and Methodologies

The project combines detection engineering, threat hunting, incident response, cloud security, and secure software delivery. Evidence is documented separately from conclusions.

## Current Threat Hunt: Storm-3429 (Kubernetes Extension)

**Phase 1 — completed:** [Storm-3429 | Ivanti ITSM proactive threat hunt](https://github.com/jbanday808/apt-threat-hunting-public/tree/main/threat-hunt/storm-3429) documents the December 24, 2026 Microsoft cloud training investigation. It reviewed 17,023 Microsoft Graph records against 26 published network indicators, found zero exact matches, and remained **inconclusive** because of evidence gaps. The original case study remains the authoritative record.

**Phase 2 — planned:** A threat-intelligence-informed EKS lab hunt for potentially unauthorized container shell activity and unusual Kubernetes identity activity, using Falco-style alerts, the local triage workflow, and, where available in an authorized lab, GuardDuty, EKS audit logs, and CloudTrail. The [Microsoft December 22, 2026 campaign report](https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/) documented access to AKS administrator credentials; it did not establish container shell execution. This extension evaluates a possible follow-on behavior in Amazon EKS, not an observed Storm-3429 intrusion.

**Investigation boundaries:** Collect and correlate authorized telemetry, distinguish synthetic examples from live findings, verify activity against change records, and document evidence gaps and analyst disposition. No AWS deployment or containment has been performed for this extension, and no outcome is claimed yet.

## Case Studies

These case studies demonstrate hands-on malware analysis, threat hunting, detection engineering, IOC enrichment, MITRE ATT&CK mapping, Splunk investigations, and incident response documentation.

### Remcos RAT Investigation

Completed malware analysis and threat hunting investigation covering:

- Static Analysis
- Dynamic Analysis
- IOC Enrichment
- Threat Intelligence
- MITRE ATT&CK Mapping
- Splunk Threat Hunting Dashboard
- Detection Engineering
- Incident Response Documentation

[View the Remcos RAT Case Study](case-studies/remcos/)

### Agent Tesla Investigation

Completed malware analysis and detection engineering investigation covering:

- Network Traffic Analysis
- Zeek Analysis
- Suricata Detection
- YARA Detection
- Threat Intelligence
- IOC Development
- Splunk Detection Engineering

[View the Agent Tesla Case Study](case-studies/agenttesla/)

### Additional investigation case studies

- [Gootloader](case-studies/gootloader/)
- [Lumma Stealer](case-studies/lumma-stealer/)
- [Remcos HTA analysis](case-studies/remcos-hta-cyberchef/)
- [Turla Neuron](case-studies/turla-neuron/)

Each case is documented as research or lab evidence; the findings are not claims of a production compromise.

## Technology Stack

| Technology | Purpose |
| --- | --- |
| AWS | Cloud platform |
| Amazon EKS | Kubernetes platform |
| Terraform | Infrastructure as Code |
| GitHub Actions | CI/CD automation |
| GitHub OIDC | Secure AWS authentication |
| Docker | Containerization |
| Python | Threat triage automation |
| Falco | Runtime threat detection |
| GuardDuty Runtime Monitoring | AWS-native runtime monitoring |
| MITRE ATT&CK | Threat mapping |

## Key Capabilities

- Secure AWS authentication using GitHub OIDC
- Infrastructure as Code with Terraform
- Automated CI/CD using GitHub Actions
- Container security scanning with CodeQL and Trivy
- SBOM generation and software supply chain validation
- Amazon EKS deployment automation
- Falco runtime threat detection
- AWS GuardDuty Runtime Monitoring
- AI-assisted threat triage
- Automated incident report generation

## Validation Highlights

### Amazon EKS Deployment

![Amazon EKS Deployment](img/aiagent/deploy-ai-triage-workload-success.png)

This workflow confirms successful deployment of the AI triage workload to Amazon EKS, validating the automated delivery process.

### GitHub Actions Automation

![GitHub Actions Automation](img/aiagent/github-workflow.png)

This view demonstrates automated testing, security validation, image builds, and deployment workflows that support consistent DevSecOps operations.

### GuardDuty Runtime Monitoring

![GuardDuty Runtime Monitoring](img/aiagent/aws-guard-duty-agent.png)

This view confirms the AWS Security Agent is healthy, providing the runtime visibility required for GuardDuty monitoring on EKS worker nodes.

### Falco Runtime Detection

![Falco Runtime Detection](img/aiagent/falco-detection-evidence.png)

This alert demonstrates Falco detecting suspicious shell activity inside a container, validating Kubernetes runtime detection coverage.

### AI Threat Triage

![AI Threat Triage](img/aiagent/python-ai-triage-reports.png)

This output demonstrates automated conversion of security alerts into structured incident reports, reducing manual triage effort.

## Documentation

| Document | Purpose |
| --- | --- |
| [Architecture](docs/architecture.md) | Current architecture, workflow, and validation evidence. |
| [Rebuild AWS Environment](docs/rebuild-aws-environment.md) | Safe end-to-end rebuild guide. |
| [DevSecOps Security Automation](docs/devsecops-security-automation.md) | CI/CD, OIDC, scanning, build, push, and deploy workflow. |
| [Software Supply Chain Security](docs/software-supply-chain-security.md) | SBOM, dependency scanning, image scanning, and deployment trust. |
| [Container Security](docs/container-security.md) | Docker, EKS deployment, Falco, and GuardDuty. |
| [AWS GuardDuty Security Agent](docs/aws-security-agent.md) | GuardDuty agent purpose, validation, and response value. |
| [Cloud Incident Response](docs/cloud-incident-response.md) | Detection, triage, investigation, recommendations, and reports. |
| [Tester Guide](docs/tester-guide.md) | No-AWS review, reproduction, and feedback checklist. |
| [Detection Evaluation Matrix](docs/detection-evaluation-matrix.md) | Three offline evidence-quality scenarios and verified local test results. |

## Repository Structure

| Path | Purpose |
| --- | --- |
| `.github/workflows` | DevSecOps automation workflows. |
| `ai-triage` | Python alert triage and incident report generation. |
| `docs` | Architecture and security documentation. |
| `falco` | Falco Helm values and custom runtime detection rules. |
| `k8s/ai-triage` | Kubernetes deployment manifest for the AI triage workload. |
| `terraform/backend` | Terraform backend resources for state and locking. |
| `terraform/eks` | Amazon EKS and Terraform-managed VPC infrastructure. |
| `tests` | Pytest validation for the AI triage workflow. |

## References

See supporting documentation for complete references:

- [Architecture](docs/architecture.md)
- [Cloud Incident Response](docs/cloud-incident-response.md)
- [DevSecOps Security Automation](docs/devsecops-security-automation.md)
- [Software Supply Chain Security](docs/software-supply-chain-security.md)

## Contributing and security

Use the [portfolio feedback issue template](.github/ISSUE_TEMPLATE/portfolio-feedback.md) for sanitized review feedback, [CONTRIBUTING.md](CONTRIBUTING.md) for local checks, and [SECURITY.md](SECURITY.md) for private vulnerability reporting. See [CHANGELOG.md](CHANGELOG.md) for version history.

## Author

James Banday

Threat Hunter | Cyber Intrusion Analyst | Cloud Security | Kubernetes | DevSecOps | Incident Response

GitHub:
https://github.com/jbanday808/ai-powered-threat-detection-platform

LinkedIn:
https://www.linkedin.com/in/james-allen-morta-banday-62a391128/

This project demonstrates practical cloud security, Kubernetes security, DevSecOps automation, threat detection, threat hunting, malware analysis, incident response, and AI-assisted security operations within Amazon EKS.

The portfolio showcases hands-on experience with cloud-native security, detection engineering, malware investigations, threat intelligence, Splunk-based threat hunting, runtime monitoring, and incident response workflows used by modern security operations teams.
