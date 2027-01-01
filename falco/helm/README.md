# Falco Configuration

Helm is a tool for managing applications in Kubernetes. The [values.yaml](values.yaml) file contains settings used to configure Falco and its alert dashboard in the documented lab.

| Section | Simple explanation |
|---|---|
| Controller and driver | Define the monitoring service and its connection to system events. |
| Collectors | Include container and Kubernetes context in alerts. |
| Falco | Determines alert detail, format and output. |
| Falcosidekick | Passes alerts to an optional web dashboard. |
| Resources | Defines requested and maximum memory and processing capacity. |

**Review boundary:** These are historical settings, not approved production defaults. The previous public HTTP interface and privileged monitoring settings require security review before any deployment. No configuration changes or AWS deployment are necessary to review the portfolio.

[Runtime detection overview](../../docs/falco-runtime-detection.md) · [UI access guidance](../../docs/falcosidekick-domain-access.md) · [Project overview](../../README.md)
