# DevSecOps Security Automation

DevSecOps adds security checks to the software delivery process. This repository uses GitHub Actions to verify code and build a container without needing AWS credentials for routine checks.

## Pipeline in simple terms

Code changes → validation and tests → security scans → component inventory (SBOM) → container build and image scan → **manual, authorized cloud release only** → runtime monitoring.

| Workflow | Purpose |
|---|---|
| [CI validation](../.github/workflows/ci.yml) | Checks Python and Terraform code. |
| [CodeQL](../.github/workflows/codeql.yml) | Looks for insecure Python code patterns. |
| [Security scanning](../.github/workflows/security.yml) | Scans the filesystem and creates an SBOM. |
| [Docker build](../.github/workflows/docker-build.yml) | Builds and scans the exact image; publishing is gated. |
| [EKS deployment](../.github/workflows/deploy-eks.yml) | Runs only after a successful manually initiated cloud release. |

## Beginner-friendly review

1. Open the repository Actions tab and choose the desired commit.
2. Check CI, CodeQL, Security Scanning and Build and scan image results.
3. Confirm that a routine push did not publish to Amazon ECR or deploy EKS.
4. Record which checks passed, failed or were skipped. Do not trigger an AWS release to review the portfolio.

GitHub OIDC allows short-lived AWS authentication for the manual release; it avoids long-lived AWS access keys. Terraform apply remains separate and manual.

## Troubleshooting

| Problem | What to check |
|---|---|
| Scan flags a legitimate Windows service identity | Verify the original evidence and scanner finding; do not silence secret scanning. |
| Container dependency finding | Review the Python 3.12 runtime, exact scanned image and package findings; do not bypass the scan. |
| AWS sign-in fails during an authorized release | Ask the owner to review the restricted role and registry permissions. Routine review does not need AWS access. |

[Supply chain checks](software-supply-chain-security.md) · [Full review instructions](portfolio-guide.md) · [Architecture](architecture.md)
