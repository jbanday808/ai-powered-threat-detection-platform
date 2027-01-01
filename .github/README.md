# GitHub Automation and Feedback

The `.github` folder contains the automated security checks and feedback tools used to maintain this project.

## Workflows

| Workflow | What it does |
|---|---|
| [CI validation](workflows/ci.yml) | Checks Python code and Terraform configuration. |
| [CodeQL](workflows/codeql.yml) | Reviews the source code for possible security issues. |
| [Security scanning](workflows/security.yml) | Checks dependencies and records software components. |
| [Container build and scan](workflows/docker-build.yml) | Builds and checks the container image; cloud publishing is separate. |
| [EKS deployment](workflows/deploy-eks.yml) | Supports the documented AWS deployment only after an approved manual cloud release. |

## Reviewer feedback

Use the [portfolio feedback template](ISSUE_TEMPLATE/portfolio-feedback.md) to report a finding or suggest an improvement. Do not include passwords, credentials, private logs or unredacted evidence.

## How to review

1. Open the repository's Actions tab and select a commit.
2. Review which checks passed, failed or were skipped.
3. Record any gaps and use the feedback template to submit sanitized observations.

Routine validation does not publish an image to AWS or deploy EKS. No cloud account or credentials are needed for ordinary portfolio review.

[Detailed workflow guide](../docs/devsecops-security-automation.md) · [Security policy](../SECURITY.md) · [Project overview](../README.md)
