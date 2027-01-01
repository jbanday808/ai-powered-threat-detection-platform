# Cloud Infrastructure (Terraform)

Terraform is a tool for describing cloud resources as configuration files. This project documents the AWS foundation of the historical EKS training lab.

| Folder | Purpose |
|---|---|
| [Backend](backend/README.md) | Safely stores Terraform's infrastructure records and coordinates updates. |
| [EKS foundation](eks/README.md) | Describes the network, Kubernetes cluster and worker computers. |

## How to read the files

- `main.tf`: Resources Terraform is designed to manage.
- `variables.tf`: Configurable inputs.
- `providers.tf`: Terraform and AWS provider requirements.
- `outputs.tf`: Information returned after approved operations.
- `.terraform.lock.hcl`: Automatically generated provider versions and checksums; do not edit by hand.

No AWS account or deployment is required to review the portfolio. Cloud changes require separate owner approval, a reviewed plan and cost assessment.

[Full reviewer guide](../docs/portfolio-guide.md) · [Historical AWS rebuild reference](../docs/rebuild-aws-environment.md) · [Project overview](../README.md)
