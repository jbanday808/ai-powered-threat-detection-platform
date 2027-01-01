# Runtime Detection

Falco watches activity inside running containers and reports behavior that may need investigation. A container is a packaged application; an alert is a clue, not proof of an incident.

| File or folder | What it does |
|---|---|
| [Helm configuration](helm/README.md) | Describes how the monitoring service is configured in the historical lab. |
| [Detection rules](rules/README.md) | Describes the conditions that generate alerts. |

**How to review:** Read the rules, open the [historical alert evidence](../docs/evidence/README.md), and compare it with the [example IR summary](../docs/examples/terminal-shell-review.md). No running cluster or new detection test is required.

[Detailed runtime review](../docs/falco-runtime-detection.md) · [Project overview](../README.md)
