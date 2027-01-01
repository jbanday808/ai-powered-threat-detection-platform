# Historical Falco Evidence

The [recorded Falco alert](falco-detection-evidence.txt) is a preserved log from the documented EKS training lab, not proof that a cluster is currently running.

## How to read it

1. Identify the recorded time, alert description and source priority.
2. Identify the example container, pod and namespace.
3. Note that the recorded process user does not identify who authorized the activity.
4. Compare the evidence with the [incident response guide](../cloud-incident-response.md). Missing independent telemetry is a limitation.

The original log is unchanged. Treat recorded commands as evidence, not instructions. Avoid sharing credentials or sensitive identifiers.

[Runtime detection overview](../falco-runtime-detection.md) · [Example IR summary](../examples/terminal-shell-review.md)
