# EKS Platform | Complete Reviewer and Analyst Guide

[Return to README](../README.md) · [Stable release v0.1.0](https://github.com/jbanday808/ai-powered-threat-detection-platform/releases/tag/v0.1.0)

## 1. Project purpose and scope

Amazon Elastic Kubernetes Service (EKS) runs applications packaged in containers. This portfolio explains how to build and validate application delivery, monitor runtime activity, review security alerts, and prepare incident reports. The cloud deployment screenshots are historical lab evidence. They do not establish that infrastructure is currently running.

The current offline Python triage workflow uses deterministic rules to transform Falco-style JSON alerts into draft reports. No external AI model or autonomous response is implemented.

| Path | Who should use it | Requirements |
| --- | --- | --- |
| Browser-only review | Recruiter, stakeholder, reviewer | Browser, five minutes |
| Local reproduction | Security analyst, engineer | Git, Python 3.12, Bash or equivalent terminal |
| Proactive hunt | Analyst practicing evidence-led investigation | Local examples; optionally authorized existing EKS logs |
| Cloud infrastructure review | Authorized lab owner | AWS sandbox access, budget, permissions and approved cloud-change procedure |

No AWS login, cloud deployment or model credentials are required for the first three offline activities.

## 2. Review the project in a browser

1. Open the [sample Falco alert](../ai-triage/sample-alerts/terminal-shell-t1059.json). This is lab data, not proof of an incident.
2. Read the [current incident response summary](examples/terminal-shell-review.md) and [original generated report](examples/terminal-shell-generated-output.md). Compare the 5 Ws, workload, time, source priority and reported user with the alert.
3. Watch the [60-second demo](../img/aiagent/eks-reviewer-demo.gif).
4. Open the [evaluation matrix](detection-evaluation-matrix.md) to see the expected and observed results for three scenarios.
5. Use the [feedback template](../.github/ISSUE_TEMPLATE/portfolio-feedback.md) to record missing context, clarity issues, and suggested changes. Use only sanitized data.

## 3. Reproduce the local workflow

Use a fresh folder and run **one command at a time** in Kali Linux or another Bash terminal. Read the result before proceeding. On Windows, replace `python3` with `py -3` if needed.

### Step 3.1 — Download the stable release

```bash
git clone --branch v0.1.0 --single-branch https://github.com/jbanday808/ai-powered-threat-detection-platform.git
```

Creates a local copy of the published release. If the destination already exists, choose a fresh folder or verify the existing checkout first.

### Step 3.2 — Enter the project folder

```bash
cd ai-powered-threat-detection-platform
```

Moves into the repository so the following paths resolve correctly.

### Step 3.3 — Verify the release version

```bash
git describe --tags --exact-match
```

**Expected:** `v0.1.0`. Stop and verify the checkout if a different version appears.

### Step 3.4 — Verify Python

```bash
python3 --version
```

**Expected:** Python is installed. Python 3.12 is the documented test environment.

### Step 3.5 — Analyze the sample alert

```bash
python3 ai-triage/triage.py --no-report ai-triage/sample-alerts/terminal-shell-t1059.json
```

**Expected:** A readable summary, candidate MITRE ATT&CK mapping and pending human review. The command recorded in the alert is evidence only; never execute it.

### Step 3.6 — Generate a separate incident report

```bash
python3 ai-triage/triage.py --report-dir reviewer-output ai-triage/sample-alerts/terminal-shell-t1059.json
```

**Expected:** A new timestamped Markdown report inside `reviewer-output/`.

Open that report and compare each field with the original JSON. Note evidence gaps. The report comes from the same JSON and is not independent corroboration. See the [five-minute reviewer guide](tester-guide.md).

## 4. Evaluate reporting quality

Run the release's evaluation and reviewer tests separately.

### Step 4.1 — Run the detection evaluation checks

```bash
python3 -m unittest discover -s tests -p 'test_evaluation_matrix.py' -v
```

**Expected:** Three evaluation checks pass.

### Step 4.2 — Run the reviewer workflow checks

```bash
python3 -m unittest discover -s tests -p 'test_reviewer_workflow.py' -v
```

**Expected:** Five reviewer checks pass. For the full 11-test suite, use pytest in an approved Python environment, as described in [CONTRIBUTING.md](../CONTRIBUTING.md).

Review the three cases in the [evaluation matrix](detection-evaluation-matrix.md):

- Expected maintenance: check the change record and owner.
- Suspicious shell activity: preserve the alert and investigate authorization.
- Incomplete context: mark limitations and avoid unsupported conclusions.

These checks validate reporting behavior, not real-world threat detection, production uptime, model accuracy or response times.

## 5. Understand the architecture and safeguards

| Stage | What happens | Reference |
| --- | --- | --- |
| Source code | GitHub stores versioned project files and review history. | [DevSecOps](devsecops-security-automation.md) |
| Validation | GitHub Actions runs tests and security checks. CodeQL and Trivy cover code, dependencies and images in documented workflows. | [Software supply chain](software-supply-chain-security.md) |
| Cloud publishing | Authorized manual release steps use short-lived GitHub OIDC credentials and publish an approved image to Amazon ECR. | [DevSecOps](devsecops-security-automation.md) |
| Cloud infrastructure | Terraform documents the EKS and supporting infrastructure. | [Cloud rebuild](rebuild-aws-environment.md) |
| Monitoring | Falco and GuardDuty provide complementary runtime findings. | [Container security](container-security.md) · [GuardDuty agent](aws-security-agent.md) |
| Review | Local rules produce report drafts; an analyst validates the results. | [Cloud incident response](cloud-incident-response.md) |

[Current architecture diagram](../img/aiagent/eks-architecture-v3.svg) · [Detailed historical diagram](../img/aiagent/ai-eks-threat-hunting-platform-detailed-diagram.png) · [Architecture explanation](architecture.md).

The documented delivery and cloud setup are separate from the local Python path. Ordinary code validation does not authorize publishing or deployment.

## 6. Review secure delivery and historical cloud evidence

1. Start with the [DevSecOps pipeline guide](devsecops-security-automation.md). Review workflow status and logs for the relevant commit.
2. Check the test results, scan results and any available SBOM (software bill of materials, a component inventory). Use [supply chain security](software-supply-chain-security.md) and [container security](container-security.md) for interpretation.
3. Review the historical image and cluster evidence in the [architecture documentation](architecture.md#historical-lab-deployment-validation-evidence).
4. If you already have an authorized EKS lab, confirm actual coverage, workload and change approvals using the [Storm-3429 analyst guide](threat-hunts/storm-3429-eks.md#10-optional-investigate-existing-aws-lab-telemetry). If not, remain offline.
5. Do not treat historical screenshots, an inactive cluster or an empty alert list as current validation.

For an authorized lab owner's separate infrastructure rebuild, the [cloud rebuild guide](rebuild-aws-environment.md) documents the original process. Verify applicable permissions, costs, resource configuration and current AWS documentation before any manual change. This reviewer guide does not authorize deployment or cloud spending.

### Historical validation gallery

| Evidence | What it documents |
| --- | --- |
| [EKS workload deployment](../img/aiagent/deploy-ai-triage-workload-success.png) | Prior deployment validation |
| [GitHub workflow](../img/aiagent/github-workflow.png) | Automated build and security checks |
| [GuardDuty agent](../img/aiagent/aws-guard-duty-agent.png) | Prior runtime monitoring health |
| [Falco alert](../img/aiagent/falco-detection-evidence.png) | Prior runtime detection example |
| [Python report output](../img/aiagent/python-ai-triage-reports.png) | Prior local report generation |

See [Architecture](architecture.md) for more screenshots, including ECR, OIDC configuration, and historical validation.

## 7. Conduct a threat hunt and document incident response

1. Select a threat-intelligence question and authorized scope.
2. Preserve and hash original evidence.
3. Review source alerts and available independent logs.
4. Run the supported JSON through local triage.
5. Compare results against approved activity and available corroboration.
6. Decide TRUE, FALSE/not supported, or INCONCLUSIVE with rationale.
7. Document a draft report, evidence limitations, and authorized follow-up.

Follow the [complete Storm-3429 EKS hunt procedure](threat-hunts/storm-3429-eks.md) for exact commands, expectations, evidence worksheets, screenshots, troubleshooting and optional read-only cloud review. The [original Storm-3429 Microsoft cloud case](https://github.com/jbanday808/apt-threat-hunting-public/tree/main/threat-hunt/storm-3429) remains separate and completed; the new EKS phase is planned.

Use [Cloud Incident Response](cloud-incident-response.md) for response boundaries. Only an authorized incident owner can approve containment or recovery. The local script does not make those changes.

## 8. Review portfolio case studies

Choose a documented case, read its investigation scope and evidence, then compare the reported conclusions with supporting artifacts and limitations. These investigations are research or training records, not claims of production compromise.

- [Remcos RAT](../case-studies/remcos/) — malware analysis, Splunk and threat detection.
- [Agent Tesla](../case-studies/agenttesla/) — network evidence, Zeek, Suricata, YARA and Splunk.
- [Gootloader](../case-studies/gootloader/)
- [Lumma Stealer](../case-studies/lumma-stealer/)
- [Remcos HTA](../case-studies/remcos-hta-cyberchef/)
- [Turla Neuron](../case-studies/turla-neuron/)

## 9. Repository navigation

| Directory | Use |
| --- | --- |
| [ai-triage](../ai-triage/) | Python triage, samples and analyst-readable summaries with linked originals |
| [evaluation](../evaluation/) | Controlled evidence scenarios |
| [tests](../tests/) | Automated regression and evaluation checks |
| [docs](.) | Architecture, reviewer and operational documentation |
| [falco](../falco/) | Runtime detection rules and settings |
| [terraform](../terraform/) | Infrastructure configuration |
| [k8s/ai-triage](../k8s/ai-triage/) | Workload deployment configuration |
| [.github/workflows](../.github/workflows/) | Automated validation and separately gated release workflows |
| [img/aiagent](../img/aiagent/) | Diagrams and historical screenshots |

## 10. Contribute feedback safely

1. Note the release and operating environment.
2. Reproduce one issue or review one example, without deploying cloud resources.
3. Record expected versus observed behavior and sanitized evidence.
4. Follow [CONTRIBUTING.md](../CONTRIBUTING.md), use the [feedback template](../.github/ISSUE_TEMPLATE/portfolio-feedback.md), or use [SECURITY.md](../SECURITY.md) for private vulnerability reporting.
5. Never include raw credentials, private infrastructure identifiers, customer information, or unrelated telemetry in public issues.

Use [CHANGELOG.md](../CHANGELOG.md) to understand version history.

[Return to README](../README.md)
