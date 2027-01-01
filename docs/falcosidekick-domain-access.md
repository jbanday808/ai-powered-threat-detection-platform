# Falcosidekick UI Access

The Falcosidekick web interface lets an authorized analyst view Falco alerts. The project contains historic ingress configuration, not a confirmed running public service. Public hostnames and credentials should not be copied into documentation.

## How it works

Browser → approved private or authenticated connection → UI service → Kubernetes pod.

## Review steps

1. For a browser-only portfolio review, open the [historical evidence](evidence/README.md) or [example IR summary](examples/terminal-shell-review.md). No login or cloud deployment is required.
2. In an approved existing lab, verify that the UI service and endpoints are present.
3. Ask the lab owner to confirm permitted access, authentication and certificate configuration before connecting. Prefer private access and encrypted HTTPS; do not expose an unauthenticated monitoring interface.
4. If the interface cannot be reached, record the service status and work with the authorized owner. Do not create a public load balancer or DNS record during review.

## Optional read-only checks

Confirm the approved Kubernetes context before running either command.

**Command 1 — Review the existing UI service.**

```bash
kubectl get svc -n falco falco-falcosidekick-ui
```

**Command 2 — Review its existing endpoints.**

```bash
kubectl get endpoints -n falco falco-falcosidekick-ui
```

**Command 3 — Review existing ingress.**

```bash
kubectl get ingress -n falco
```

Historical configuration in [Helm values](../falco/helm/values.yaml) must be assessed by the owner before use. Do not reuse default credentials, embed secrets, or assume historical DNS is safe or operational. No networking configuration is changed by these checks.

[Container security](container-security.md) · [Runtime detection](falco-runtime-detection.md)
