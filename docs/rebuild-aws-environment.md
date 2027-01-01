# AWS Environment Rebuild — Owner Reference

This explains how the historical EKS lab was configured. A portfolio reviewer does **not** need to rebuild it. The current local review works without an AWS account.

## Review before any cloud operation

| Phase | What it means |
|---|---|
| 1. Scope and approval | Confirm the responsible owner, correct account, region, budget and approved changes. |
| 2. Infrastructure | Review Terraform backend, cluster and registry configuration; keep state and secrets private. |
| 3. Security monitoring | Review documented Falco and GuardDuty components and configuration. |
| 4. Delivery checks | Validate code, build and scan the image, and review the manual cloud-release boundary. |
| 5. Verification | Record existing workload health, logs and approved outcomes. |

No create, apply, destroy, publication, deployment or live detection test is part of the offline review. Cloud resources may incur charges; configuration and service availability may change.

**Detailed historical reference:** [Original 24-step rebuild notes](reference/rebuild-aws-environment.md). These are historical owner notes, not live instructions or authorization; revalidate current prerequisites, security settings and costs before using them.

[Five-minute offline reviewer guide](tester-guide.md) · [Architecture](architecture.md) · [DevSecOps](devsecops-security-automation.md)
