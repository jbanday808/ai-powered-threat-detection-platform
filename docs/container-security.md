# Container Security

A container packages an application so it can run consistently. This project documents checks before release and monitoring while a workload runs.

| Stage | What it does |
|---|---|
| Build | The [Dockerfile](../Dockerfile) uses Python 3.12 slim and packages the local triage application. |
| Scan | Trivy checks the repository and exact built container image for configured high and critical vulnerabilities. |
| Release | Publishing to Amazon ECR requires a separate manual workflow; routine validation does not deploy AWS. |
| Monitor | Falco and AWS GuardDuty Runtime Monitoring document suspicious container behavior in the historical EKS lab. |

## Review the evidence

1. Read the [architecture](architecture.md) and [DevSecOps checks](devsecops-security-automation.md).
2. Open a [sample security alert](../ai-triage/sample-alerts/terminal-shell-t1059.json).
3. Compare it with the [IR summary](examples/terminal-shell-review.md).

**Remember:** Passing security scans does not guarantee that software is safe. An alert is a reason to investigate, not a confirmed incident.

[Detailed local review](portfolio-guide.md) · [Falco](falco-runtime-detection.md) · [GuardDuty](aws-security-agent.md)
