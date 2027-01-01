# Architecture

This platform shows how security alerts can be reviewed and converted into incident response reports. Amazon EKS runs containerized applications; the previous cloud lab is documented below. The current offline Python tool uses rules, not an external AI model, and leaves decisions to a human reviewer.

**Start here:** Look at Figure 1, then follow the [five-minute reviewer guide](tester-guide.md). The two paths below distinguish what can be reproduced locally from historical cloud evidence and planned features.

## Architecture Diagrams

### High-Level Architecture

![Current architecture](../img/aiagent/eks-architecture-v3.svg)

Figure 1. Reproducible local review, documented historical cloud lab, manual release boundary and planned model-backed enrichment.

### Detailed DevSecOps Architecture

![Detailed Architecture](../img/aiagent/ai-eks-threat-hunting-platform-detailed-diagram.png)

Figure 2. Historical end-to-end DevSecOps workflow including GitHub Actions, OIDC authentication, Terraform validation, Python testing, CodeQL, Trivy, SBOM generation, Docker image build, Amazon ECR, Amazon EKS deployment, AWS Security Agent, GuardDuty runtime monitoring, rule-based triage, and incident response.

## Architecture Workflow

### Documented cloud lab

Git push → GitHub Actions validation → Terraform/Python checks → CodeQL/Trivy/SBOM → local image build and scan → **manual approved publication using OIDC** → ECR → **approved EKS deployment** → runtime monitoring.

### Current no-AWS reviewer path

Local sample Falco-style JSON → deterministic Python triage → Markdown report draft → human evidence validation and response decision.

Model-backed alert enrichment is not implemented. No autonomous containment, restart, or deployment is performed by the local tool.

## Technology Stack

| Technology | Purpose |
| --- | --- |
| Terraform | Builds the EKS foundation and supporting AWS infrastructure. |
| GitHub Actions | Automates validation and build; cloud publishing and deployment are separately gated. |
| GitHub OIDC | Provides short-lived AWS authentication without long-term access keys. |
| Pytest / unittest | Validates the rule-based reporting and reviewer workflow. |
| CodeQL | Performs static analysis for Python code. |
| Trivy | Scans the filesystem and container images for vulnerabilities. |
| SBOM | Documents software components in CycloneDX format. |
| Docker | Packages the AI triage workload as a container image. |
| Amazon ECR | Stores validated container images. |
| Amazon EKS | Runs Kubernetes workloads and runtime security tooling. |
| Falco | Provides open-source runtime threat detection. |
| AWS Security Agent | Supports AWS-native runtime visibility on EKS worker nodes. |
| AWS GuardDuty Runtime Monitoring | Produces AWS-native runtime security findings. |
| Python | Powers deterministic local alert triage and report generation. |
| MITRE ATT&CK | Maps detections to known adversary techniques. |

## Completed Milestones

- GitHub Actions CI/CD
- GitHub OIDC Authentication
- CodeQL Static Analysis
- Trivy Security Scanning
- SBOM Generation
- Docker Build Pipeline
- Amazon ECR Integration
- Amazon EKS Deployment Pipeline
- GuardDuty Runtime Monitoring
- AWS Security Agent
- Falco Runtime Detection Validation
- AI Triage Unit Testing

## Historical Lab Deployment Validation Evidence

### EKS Cluster Deployment

![EKS Cluster Deployment](../img/aiagent/deploy-ai-triage-workload-success.png)

Historical screenshot of the EKS lab deployment. It does not establish current cluster health.

### Amazon ECR Repository

![Amazon ECR Repository](../img/aiagent/ai-eks-triage-ecr.png)

Amazon ECR repository used for storing container images.

### GitHub Actions Workflows

![GitHub Actions Workflows](../img/aiagent/github-workflow.png)

The screenshot shows historical workflows. Today routine pushes validate and build; AWS publication and deployment are separately gated.

### GitHub OIDC Configuration

![GitHub OIDC Configuration](../img/aiagent/aws-github-repo-variables.png)

GitHub Actions uses OIDC federation and temporary credentials instead of long-lived AWS access keys.

### GuardDuty Runtime Monitoring

![GuardDuty Runtime Monitoring](../img/aiagent/aws-guard-duty-agent.png)

The screenshot documents AWS Security Agent and GuardDuty Runtime Monitoring health in the prior EKS lab; this is not a claim of a currently running cluster.

### Falco Runtime Detection Test

![Nginx Falco Test](../img/aiagent/nginx-falco-test.png)

![Nginx Falco Test Results](../img/aiagent/nginx-falco-test-results.png)

![Falco Detection Evidence](../img/aiagent/falco-detection-evidence.png)

Falco successfully detected shell activity inside a Kubernetes container and generated runtime security alerts.

### Triage Validation

![Pytest Passed](../img/aiagent/pytest-passed.png)

![Python AI Triage Reports](../img/aiagent/python-ai-triage-reports.png)

Python unit tests passed successfully and incident reports were automatically generated.

## Security Validation Results

Validated Controls:

- GitHub OIDC Authentication
- Infrastructure as Code Validation
- Python Static Validation
- Unit Testing
- CodeQL Static Analysis
- Trivy Filesystem Scanning
- SBOM Generation
- Docker Image Security Scanning
- Runtime Threat Detection
- GuardDuty Runtime Monitoring
- MITRE ATT&CK Mapping
- Rule-Based Incident Triage
