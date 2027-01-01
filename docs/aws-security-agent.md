# AWS GuardDuty Security Agent

GuardDuty is an AWS security service. Its runtime agent helps monitor activity in an existing Kubernetes environment. Falco is the project's documented open-source monitoring layer; GuardDuty provides additional AWS-native findings.

## What to review

1. Open the [historical architecture evidence](architecture.md#historical-lab-deployment-validation-evidence).
2. For an explicitly authorized existing EKS lab only, review the installed add-on and its health; no installation is required for the portfolio.
3. Compare available GuardDuty findings with Falco alerts and independent workload or audit evidence. Record any unavailable logs.

## Optional read-only checks

Before using these commands, confirm the approved account/region and the existing cluster context; `EKS_CLUSTER_NAME` and `AWS_REGION` are owner-supplied lab variables.

**Command 1 — See the existing GuardDuty add-on status.**

```bash
aws eks describe-addon \
  --cluster-name "$EKS_CLUSTER_NAME" \
  --addon-name aws-guardduty-agent \
  --region "$AWS_REGION"
```

**Command 2 — List existing GuardDuty pods.**

```bash
kubectl get pods -A | grep -i guardduty
```

If records are unavailable, document the coverage gap; do not enable a service or create resources for this review.

[Cloud incident response](cloud-incident-response.md) · [Optional read-only investigation](threat-hunts/storm-3429-eks.md#10-optional-investigate-existing-aws-lab-telemetry)
