# AI Triage Deployment

The [deployment.yaml](deployment.yaml) file describes how Kubernetes is intended to run the triage application in the historical lab.

| Setting | Simple explanation |
|---|---|
| Name and namespace | Identify and organize the workload. |
| Replicas | Specify the intended number of application instances. |
| Image | Refers to the packaged application; the placeholder is filled only by an approved workflow. |
| Startup | Starts the Python triage helper inside the lab container. |

The triage tool organizes existing alerts; it does not monitor a cluster by itself or automatically contain threats.

**Review only:** Read the configuration, then follow the [offline reviewer guide](../../docs/tester-guide.md). Do not deploy this manifest as part of a portfolio review.

[Architecture](../../docs/architecture.md) · [Cloud incident response](../../docs/cloud-incident-response.md)
