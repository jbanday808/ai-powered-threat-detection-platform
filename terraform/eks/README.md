# EKS Foundation

Amazon EKS is a managed Kubernetes service for running applications packaged in containers. This module describes the network and worker resources used in the historical training lab; it is not evidence that a cluster is currently running.

## What this module describes

| Resource | Simple explanation |
|---|---|
| Virtual private cloud (VPC) | The project's network. |
| Public and private subnets | Network sections that separate different types of resources. |
| Gateways and route tables | Define how network traffic is routed. |
| IAM roles | Define permissions for the cluster and worker computers. |
| EKS cluster | Manages the Kubernetes applications. |
| Managed worker group | Provides the computers that host workloads. |

## Files in this folder

| File | Purpose |
|---|---|
| [main.tf](main.tf) | Defines the network, permissions, cluster and worker group. |
| [variables.tf](variables.tf) | Defines adjustable region, network and capacity values. |
| [providers.tf](providers.tf) | Configures the AWS provider and shared state storage. |
| [outputs.tf](outputs.tf) | Returns information about configured resources. |
| [terraform.tfvars.example](terraform.tfvars.example) | Example inputs for an authorized owner to review. |
| [.terraform.lock.hcl](.terraform.lock.hcl) | Generated provider version and checksum record; left unchanged. |

**Review steps:** Read the architecture and configuration first, identify the intended resources and consider cost and access boundaries. This module does not itself establish that Falco, GuardDuty or the triage workload is deployed.

Historical public endpoint settings, network costs and permissions require an authorized owner's review before cloud use. No deployment or cleanup is necessary to evaluate the portfolio.

[Architecture](../../docs/architecture.md) · [Historical owner rebuild reference](../../docs/rebuild-aws-environment.md) · [Earlier detailed EKS notes](https://github.com/jbanday808/ai-powered-threat-detection-platform/blob/f949c5839c8e52ff5dfde929bae43ca63346376b/terraform/eks/README.md)
