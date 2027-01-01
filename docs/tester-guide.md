# Five-minute reviewer guide

**Purpose:** Evaluate the quality of the EKS security-alert triage and incident-report workflow. This is a portfolio lab, not a live monitoring service or a production incident response system.

## 1. Choose a review path

| Path | Time | Requirements |
| --- | --- | --- |
| Read an example | 5 minutes | Browser only |
| Reproduce the report locally | 5–10 minutes | Python 3.12 and a local checkout |
| Validate code | 10 minutes | Python and pytest |

No AWS account, cloud credentials, cluster, Docker deployment, or malware execution is required for these paths. The current triage engine is deterministic, rule-based Python; model-backed summarization is a future enhancement. Watch the [60-second demo](../img/aiagent/eks-reviewer-demo.gif) or review the [evaluation matrix](detection-evaluation-matrix.md) for three offline scenario results.

## 2. Start with one example

[Open the sample alert](../ai-triage/sample-alerts/terminal-shell-t1059.json). This lab example represents a shell observed in a container. It is not evidence of a real incident. Review the alert ID, time, workload, image, reported user, and parent process. The input can support investigation but does not establish who authorized the activity or whether the workload was compromised.

Read the [current incident response summary](examples/terminal-shell-review.md), then compare its findings, [refined generated draft](examples/terminal-shell-current-report.md) and [original generated report](examples/terminal-shell-generated-output.md) with the sample JSON. Use the 5 Ws to identify what is known and what is missing. The [eight historical report summaries](../ai-triage/reports/README.md) are also available.

## 3. Reproduce locally (optional)

From a local checkout, use Python to inspect the example without writing a report:

```bash
python3 ai-triage/triage.py --no-report ai-triage/sample-alerts/terminal-shell-t1059.json
```

To generate a fresh Markdown report in a separate output folder, use:

```bash
python3 ai-triage/triage.py --report-dir reviewer-output ai-triage/sample-alerts/terminal-shell-t1059.json
```

The displayed command in an alert is data, not a command to run. The script reads local JSON, prints analysis, and optionally writes Markdown; it makes no network requests and does not modify a workload. On Windows, use `py -3` in place of `python3` if needed.

To try the remaining included alert files without writing reports:

```bash
python3 ai-triage/triage.py --no-report
```

The helper labels missing evidence, preserves printable spacing and distinguishes escaped controls in recorded commands, rejects ambiguous JSON and records a SHA-256 fingerprint. It retains source-provided candidate tags and displays mapping notes and conflicting timestamps for analyst review; suggestions are not confirmed detections. Retain the source JSON as original evidence. Only unchanged, allowlisted bundled examples receive an automatic training label. Use the explicit `--lab` flag for other authorized training records; otherwise no incident category is assigned automatically.

## 4. Evaluate the result

| Review area | Question |
| --- | --- |
| Accuracy | Do the time, alert type, namespace, pod, image and user match the source JSON? |
| Evidence | What information is missing before you could reach a conclusion? |
| Decision | Does the report distinguish an observed alert from confirmed compromise? |
| Response | What would you investigate first, and who should authorize any next action? |
| Usability | Can you understand the alert and the next decision without a cloud deployment? |

Use one sanitized alert/report pair. Do not submit production telemetry, keys, credentials, internal addresses, personal data, or customer information.

## 5. Share feedback

In a [portfolio feedback issue](../.github/ISSUE_TEMPLATE/portfolio-feedback.md) or private message to the author (your choice), include:

- Scenario reviewed: example filename.
- Environment: browser-only or local Python version.
- What worked: one specific detail.
- Missing evidence: one field that would improve the investigation.
- Response workflow: one recommended change.
- Rating (optional): clarity 1–5; evidence usefulness 1–5.

This review evaluates report usefulness, not real-world detection coverage, autonomous response, AI model accuracy, or production performance. Cloud deployment is a separate, optional exercise for an authorized owner. See [architecture](architecture.md) and [cloud incident response](cloud-incident-response.md) for background.
