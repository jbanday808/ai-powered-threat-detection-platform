# Falco Runtime Detection

Falco looks for unusual activity while containers are running. Falcosidekick forwards alerts; its UI displays alerts for review. This portfolio documents a historical EKS lab and contains sample records for safe offline review.

## What the rules look for

| Detection | Plain-language meaning |
|---|---|
| Container shell | A terminal or shell process was reported. It may be routine troubleshooting. |
| Sensitive file access | A sensitive system file access attempt was reported. |
| Configuration-directory write | An unexpected write was reported; authorization needs checking. |
| Kubernetes exec-like activity | The activity resembles interactive workload administration. |

These rules suggest candidate MITRE ATT&CK mappings. They do not establish an attacker, a successful action or an incident on their own.

## Beginner-friendly review

1. Read the [rule definitions](../falco/rules/custom-rules.yaml) as reference.
2. Open [historical Falco evidence](evidence/README.md) and the [sample alert](../ai-triage/sample-alerts/terminal-shell-t1059.json).
3. Follow the [local reviewer guide](tester-guide.md) to inspect the report without a cluster.
4. Record the alert time, workload, source priority, what was observed and what you still need to verify.

## Existing-lab checks (optional)

Only with an approved, already-running lab and the correct Kubernetes context. These commands read existing status or logs.

**Command 1 — Check Falco pod status.**

```bash
kubectl get pods -n falco
```

**Command 2 — Check existing services.**

```bash
kubectl get svc -n falco
```

**Command 3 — Review recent Falco logs.**

```bash
kubectl logs -n falco -l app.kubernetes.io/name=falco -c falco --tail=100
```

Historical installation and test helpers remain in [scripts](../scripts/README.md) as references; they are not required or authorized by a portfolio review. Do not execute recorded telemetry commands or generate live security events.

[Incident response workflow](cloud-incident-response.md) · [Detailed review](portfolio-guide.md)
