# Terraform Backend

The backend stores Terraform's infrastructure records (state) in AWS. It helps the authorized owner track what was created and avoid conflicting updates.

## What this module describes

| Resource | Simple explanation |
|---|---|
| S3 bucket | Stores infrastructure state records. |
| Versioning | Retains previous versions of the records. |
| Encryption and secure transport | Protect state at rest and require secure connections. |
| Public access and ownership controls | Help prevent public access and keep ownership with the bucket owner. |
| DynamoDB table | Coordinates state updates using a lock. Recovery and encryption are enabled. |
| Lifecycle protection | Adds protection against accidental Terraform-driven deletion. |

## Files in this folder

| File | Purpose |
|---|---|
| [main.tf](main.tf) | Defines the storage and locking resources and their safeguards. |
| [variables.tf](variables.tf) | Lists configurable names and settings. |
| [providers.tf](providers.tf) | Defines the AWS provider and version requirements. |
| [outputs.tf](outputs.tf) | Returns backend identifiers and configuration details. |
| [.terraform.lock.hcl](.terraform.lock.hcl) | Generated provider version and checksum record; left unchanged. |

**Review steps:** Read the settings, verify that the state storage protections are present, and understand what is returned by the outputs. This module does not create the EKS cluster or install monitoring tools.

State files and account details must be kept private. No creation, modification or deletion is part of the offline review. The historical deletion protection does not replace separate authorization.

[Complete reviewer guide](../../docs/portfolio-guide.md) · [Historical owner rebuild reference](../../docs/rebuild-aws-environment.md) · [Earlier detailed backend notes](https://github.com/jbanday808/ai-powered-threat-detection-platform/blob/f949c5839c8e52ff5dfde929bae43ca63346376b/terraform/backend/README.md)
