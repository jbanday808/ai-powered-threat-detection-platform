# DevSecOps Security Automation

This project uses GitHub Actions to validate code, scan security risk, build a Docker image, publish the image to Amazon ECR, and deploy the workload to Amazon EKS.

## Pipeline flow

```text
Git Push
-> GitHub Actions
-> Terraform Validation
-> Python Validation
-> Python Test Validation
-> CodeQL Static Analysis
-> Trivy Filesystem Scan
-> SBOM Generation
-> Docker Build
-> Trivy Container Image Scan
-> Manual cloud release (main branch, AWS authentication required)
-> Amazon ECR
-> Amazon EKS
-> Falco Runtime Detection
-> AWS GuardDuty Security Agent
-> GuardDuty Runtime Findings
-> Cloud Incident Response
```

## GitHub Actions

- `ci.yml` validates Python and Terraform.
- `codeql.yml` runs GitHub CodeQL static analysis for Python.
- `security.yml` runs a Trivy filesystem scan and generates a CycloneDX SBOM.
- `docker-build.yml` builds and scans the container on every main-branch push. Publishing to Amazon Elastic Container Registry (ECR) requires a manual run on main.
- `deploy-eks.yml` deploys only after a successful manual publishing run, not after routine code or documentation updates.

## OIDC authentication

GitHub Actions uses OpenID Connect to request short-lived AWS credentials. This avoids long-term AWS access keys and keeps authentication tied to the repository, branch, and IAM role trust policy.

## Security value

CodeQL reviews Python code for insecure patterns. Trivy scans the repository and container image for high and critical vulnerabilities. The SBOM documents the software components in the project. Deployment happens only after the image build and image scan complete successfully.

## Troubleshooting

| Problem | Resolution |
| --- | --- |
| Filesystem scan flags the Windows LocalSystem identity as a Google credential. | Clarified the field name in the case-study evidence. The original Windows service identity is preserved, and secret scanning stays enabled. |
| Image scan flags an older bundled setuptools package (CVE-2025-47273). | Moved the container and Python tests to Python 3.12, which no longer bundles setuptools with its installer, and removed unnecessary packaging tools from the runtime image. The triage script relies only on the standard library, so pip is not needed when the container runs. The scanner checks the exact exported image archive before it can be published. |
| AWS denies the GitHub login. | Routine build and security checks no longer require cloud access. Before a manual release, an authorized AWS administrator must verify the configured role, its restricted repository/branch trust, and registry permissions. Do not use long-lived AWS access keys as a workaround. |

**Release status:** Local build and security validation are separate from publishing and deployment. A passing routine workflow does not prove a new AWS deployment.

Terraform apply is kept manual so infrastructure changes remain deliberate and reviewable.
