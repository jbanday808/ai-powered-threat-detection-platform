# Repository Component Review Guide

[Return to project overview](../README.md) · [Complete portfolio guide](portfolio-guide.md) · [Every nested folder and its review procedure](subfolder-guide.md)

**Purpose:** A step-by-step navigation and review procedure for every major project folder. The reviewer can inspect all documentation and run local checks without an AWS account, live attack activity or an external AI model. Keep real logs and credentials private.

## GitHub automation

1. Open [GitHub Actions](../.github/workflows/) and inspect the five workflow files.
2. Review CI validation, CodeQL and security scanning results in the repository's Actions tab for the chosen commit.
3. Distinguish those routine checks from the separate Docker/image publishing and EKS deployment workflows. Do not trigger cloud publication or deployment as part of review.
4. Record commit, workflow name, outcome and limitations. [DevSecOps guide](devsecops-security-automation.md) explains the delivery path; [supply chain guide](software-supply-chain-security.md) explains checks and component inventory.

## Alert triage

1. Use the [local setup instructions](portfolio-guide.md#3-reproduce-the-local-workflow) to check out v0.1.0 and verify Python.
2. Inspect [sample alerts](../ai-triage/sample-alerts/) as text. The existing three samples describe a container shell, a sensitive-path write and suspicious execution. Confirm source metadata rather than assuming a malicious action.
3. From the repository root, display triage without creating a report:

   ```bash
   python3 ai-triage/triage.py --no-report ai-triage/sample-alerts/terminal-shell-t1059.json
   ```

4. Review all three existing alerts without writing reports:

   ```bash
   python3 ai-triage/triage.py --no-report
   ```

   To save drafts separately:

   ```bash
   python3 ai-triage/triage.py --report-dir reviewer-output
   ```
5. Compare each generated report with its original JSON and the [formatted 5 Ws incident response summary](examples/terminal-shell-review.md). A derived report is not independent corroboration. Preserve literal source evidence and note missing values. See [reviewer guide](tester-guide.md) and [incident response](cloud-incident-response.md).

## Case studies

1. Choose one investigation from the [case-study index](../case-studies/README.md).
2. Read its [5 Ws incident response summary](../case-studies/README.md), scope, linked supporting evidence and ATT&CK mapping.
3. Check whether the conclusion is supported by documented evidence. Note lab limitations and whether source data or screenshots are historical.
4. Record any questions as reviewer feedback. Do not retrieve malware, run samples or repeat attack procedures. [Portfolio case-study review](portfolio-guide.md#8-review-portfolio-case-studies).

## Documentation

1. Read the [portfolio guide](portfolio-guide.md) for a complete analyst-friendly route.
2. Use [architecture](architecture.md) and [five-minute reviewer guide](tester-guide.md) to understand the platform before investigating.
3. Follow the [Storm-3429 guide](threat-hunts/storm-3429-eks.md) for a threat-intelligence-informed, evidence-led practice exercise.
4. Check the [documentation index](README.md) for additional technology and response explanations. Historical build notes are references, not proof of current deployment.

## Evaluation

1. Inspect the [two synthetic fixtures](../evaluation/fixtures/) and the [suspicious shell sample](../ai-triage/sample-alerts/terminal-shell-t1059.json). These are separate scenarios.
2. From the repository root, run the evaluation checks:

   ```bash
   python3 -m unittest discover -s tests -p 'test_evaluation_matrix.py' -v
   ```
3. Compare actual outcomes with the [evaluation matrix](detection-evaluation-matrix.md). Expected on v0.1.0: three checks pass.
4. Record results and distinguish reporting validation from detection precision or real-world effectiveness.

## Falco

1. Read the [container security overview](container-security.md). Falco monitors running containers.
2. Inspect the [rules](../falco/rules/) and [configuration](../falco/helm/) as project artifacts; no installation or event generation is needed.
3. Review the [historical alert evidence](evidence/falco-detection-evidence.txt) and [sample alert](../ai-triage/sample-alerts/terminal-shell-t1059.json). Record what each source actually establishes and whether it is historical or synthetic.
4. If an explicitly authorized EKS lab is already running, follow the read-only log-review section of the [Storm-3429 guide](threat-hunts/storm-3429-eks.md#10-optional-investigate-existing-aws-lab-telemetry). Missing evidence is a limitation.

## Visual evidence

1. Open the [current architecture](../img/aiagent/eks-architecture-v3.svg).
2. Watch the [offline reviewer demo](../img/aiagent/eks-reviewer-demo.gif).
3. Compare historical screenshots to the [validation gallery](portfolio-guide.md#6-review-secure-delivery-and-historical-cloud-evidence).
4. Note the date and scope of each visual; do not infer current cluster health from historical screenshots. Redact sensitive information before publishing new evidence.

## Kubernetes workload

1. Review the [deployment manifest](../k8s/ai-triage/deployment.yaml) as text and identify its intended image and workload settings.
2. Compare with the [architecture guide](architecture.md) and the documented human-approval boundary.
3. If an already-running authorized lab is available, inspect existing workload status and logs through the approved read-only workflow. Do not apply the manifest, restart workloads or initiate deployment for a portfolio review.

## Lab scripts

1. Identify the historical lab helper files listed in [scripts](../scripts/README.md). Review them as project references only.
2. Use the provided static sample data and the [local triage steps](#alert-triage) instead of executing lab installation or detection-test scripts.
3. For validation use the [automated tests](#automated-tests); no AWS changes or live attack activity are required.

## Project background

1. Read [original architecture](../src/architecture.md), [security controls](../src/security-controls.md) and [lessons learned](../src/lessons-learned.md).
2. Interpret the original deployment write-up as historical; compare claims against the [current architecture and workflow](architecture.md).
3. Record any differences between historical evidence and current implemented features. Model enrichment is planned; the current triage workflow is deterministic.

## Cloud infrastructure

1. Review the [backend](../terraform/backend/) and [EKS foundation](../terraform/eks/) as configuration artifacts, without opening or sharing state contents.
2. Identify resources and their purpose, budget implications and security boundaries from the [architecture documentation](architecture.md).
3. For a reviewer, stop here: no Terraform apply, destroy, automatic approval or AWS provisioning is required. Use the local reporting path.
4. An authorized lab owner considering a separate infrastructure operation must confirm the account, region, costs, change approval, backend configuration and a reviewed plan. The [historical rebuild reference](rebuild-aws-environment.md) is not authorization to create, change or delete resources.

## Automated tests

1. Run local commands from the published checkout's repository root using Python 3.12:

   **Command 1 — Run the specified local test suite.**

   ```bash
   python3 -m unittest discover -s tests -p 'test_reviewer_workflow.py' -v
   ```

   **Command 2 — Run the specified local test suite.**

   ```bash
   python3 -m unittest discover -s tests -p 'test_evaluation_matrix.py' -v
   ```

2. Expected on v0.1.0: five reviewer checks and three evaluation checks pass. For all 11 tests, use pytest in an approved environment as explained in [CONTRIBUTING.md](../CONTRIBUTING.md).
3. Record the exact command, release, observed pass/fail counts and error messages. Do not treat a passing suite as proof of real-world detection accuracy.

## Completion checklist

- [ ] Reviewed the appropriate folder and linked evidence.
- [ ] Recorded release/commit, scope, and actual validation results.
- [ ] Distinguished historical screenshots, synthetic data, and observed live evidence.
- [ ] Used only authorized read-only evidence and local tests; no operational deployment or response.
- [ ] Documented limitations and sanitized feedback.

[Return to project overview](../README.md)
