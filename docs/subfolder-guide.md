# Complete Nested Folder Review Guide

[Return to repository overview](../README.md) · [Component guide](component-guide.md) · [Portfolio guide](portfolio-guide.md)

This index covers all 95 current repository directories (including historical report and owner-reference folders). The individual folder READMEs explain what belongs there and link back here. Existing case studies, evidence, configurations and source artifacts remain authoritative. Do not execute recorded commands or malware, initiate external scans, or change cloud infrastructure during a portfolio review.

## Choose your review path

1. Select a component or case study from the directory index below.
2. Read its brief README and original documentation, preserving the distinction between simulated, historical and observed evidence.
3. Use the appropriate step-by-step section here. Log the source, scope, observed facts, uncertainty and questions.
4. Submit sanitized feedback through [CONTRIBUTING.md](../CONTRIBUTING.md); use [SECURITY.md](../SECURITY.md) for private vulnerability reports.

## Automation review

1. Review the workflows and their purpose using the [component guide](component-guide.md#github-automation).
2. In GitHub Actions, view runs for the chosen release or commit and record actual check outcomes.
3. Confirm publishing and deployment remain separately approved; do not trigger them as part of review.
4. Use the [feedback form](../.github/ISSUE_TEMPLATE/portfolio-feedback.md). The issue-template directory is deliberately kept free of extra Markdown README files so GitHub does not mistake documentation for an issue template.

## Triage and evidence

1. Use the [portfolio setup procedure](portfolio-guide.md#3-reproduce-the-local-workflow).
2. Compare original sample JSON against its paired draft report. A report derived from the same JSON is not independent confirmation.
3. Run the no-AWS local triage procedure in the [reviewer guide](tester-guide.md). Record alert ID, time, workload and missing evidence.
4. Make a human-reviewed disposition. Do not treat source priority or a candidate ATT&CK tag as a confirmed incident.

## Case study review

1. Open the relevant case overview from the [case-study index](../case-studies/README.md).
2. Read the scope and recorded incident report before looking at supporting results or screenshots.
3. Compare conclusions with the described evidence and limitations. Distinguish a training example from an observed production event.
4. Review existing report and result files only. Do not retrieve or execute malware, tools or historical commands. Record discrepancies, missing data and follow-up questions.

## Indicator review

1. Examine the existing indicator inventory as text; do not visit or contact indicator destinations.
2. Record the indicator type, source, date and context where available.
3. In approved, existing security logs, compare only the relevant indicators and record the search scope and result. Do not interpret no matches as proof of safety.
4. Corroborate with independent evidence before drawing a conclusion. The [Storm-3429 procedure](threat-hunts/storm-3429-eks.md) illustrates evidence and decision recording.

## Detection review

1. Review the detection description, evidence source, intended purpose and documented validation notes.
2. Compare the expected behavior with historical or sanitized sample results; note missing fields and false-positive considerations.
3. Use the [local reporting tests](component-guide.md#automated-tests) where relevant. Do not reproduce attacks or deploy changes to security rules during this review.
4. Document what the detection can support, not what it might imply about an actual adversary.

## Visual review

1. Begin with the case or platform overview.
2. Inspect screenshots and diagrams for the evidence they actually show. Record the figure name, date if known and relevant observation.
3. Cross-check with the corresponding original report; screenshots are not necessarily independent evidence.
4. Sanitize personal or internal data before publishing anything new. See the [platform validation gallery](portfolio-guide.md#6-review-secure-delivery-and-historical-cloud-evidence).

## Documentation review

1. Read the [documentation index](README.md) and choose the relevant guide.
2. Prefer the current [architecture](architecture.md), [portfolio guide](portfolio-guide.md), and [Storm-3429 analyst procedure](threat-hunts/storm-3429-eks.md).
3. Treat early project write-ups and lab screenshots as historical. Check current feature status, scope and limitations before using them in conclusions.

## Test and evaluation

1. Start with a clean checkout of the published release, using the [local setup procedure](portfolio-guide.md#3-reproduce-the-local-workflow).
2. Run the relevant local tests in the [component guide](component-guide.md#automated-tests).
3. Compare actual results with the [evaluation matrix](detection-evaluation-matrix.md); note the version, checks passed and failures.
4. These checks validate the reporting workflow, not real-world detection effectiveness.

## Cloud and runtime review

1. Inspect existing configuration files as text and use the [component guide](component-guide.md#cloud-infrastructure) and [architecture](architecture.md) to understand their purpose.
2. For offline review, do not install scripts, deploy workloads, apply or destroy infrastructure, or make other cloud changes.
3. If an explicitly authorized lab is already available, use existing telemetry with the [read-only EKS hunt instructions](threat-hunts/storm-3429-eks.md#10-optional-investigate-existing-aws-lab-telemetry). Record scope, log coverage and costs where applicable.
4. Keep cloud change decisions separate and obtain approval from the authorized owner.

## Directory index

Each folder has a short landing page or an existing detailed README. The special GitHub issue template folder is documented by its parent and the automation procedure above.

### .github

| Folder | Purpose | Review steps |
| --- | --- | --- |
| [`.github`](../.github/README.md) | Automated validation and manually gated delivery settings. | [Procedure](#automation-review) |
| [`.github/ISSUE_TEMPLATE`](../.github/ISSUE_TEMPLATE/portfolio-feedback.md) | The feedback form GitHub recognizes; no extra README is added here to avoid creating another issue template. | [Procedure](#automation-review) |
| [`.github/workflows`](../.github/workflows/README.md) | Configuration for automated validation, security checks and separately approved publishing/deployment. | [Procedure](#automation-review) |

### ai-triage

| Folder | Purpose | Review steps |
| --- | --- | --- |
| [`ai-triage`](../ai-triage/README.md) | Rule-based Python alert-to-report workflow. | [Procedure](#triage-and-evidence) |
| [`ai-triage/reports`](../ai-triage/reports/README.md) | Eight formatted incident response summaries, not confirmed incidents. | [Procedure](#triage-and-evidence) |
| [`ai-triage/reports/historical`](../ai-triage/reports/historical/README.md) | Historical drafts with CAT annotations and immutable original evidence links. | [Procedure](#triage-and-evidence) |
| [`ai-triage/sample-alerts`](../ai-triage/sample-alerts/README.md) | Three Falco-style lab records that can be read as JSON and reviewed offline. | [Procedure](#triage-and-evidence) |

### case-studies

| Folder | Purpose | Review steps |
| --- | --- | --- |
| [`case-studies`](../case-studies/README.md) | Six research and training investigations; each keeps its original evidence and reports. | [Procedure](#case-study-review) |
| [`case-studies/agenttesla`](../case-studies/agenttesla/README.md) | Documented Agent Tesla research and training case; read its scope, evidence and limitations. | [Procedure](#case-study-review) |
| [`case-studies/agenttesla/references`](../case-studies/agenttesla/references/README.md) | Source context and safety notes for the Agent Tesla research case. | [Procedure](#case-study-review) |
| [`case-studies/agenttesla/reports`](../case-studies/agenttesla/reports/README.md) | Recorded findings, conclusions and limitations for the Agent Tesla case. | [Procedure](#case-study-review) |
| [`case-studies/agenttesla/rules`](../case-studies/agenttesla/rules/README.md) | Defensive detection rules artifacts for Agent Tesla. Review documented purpose, scope and validation evidence without running attacks. | [Procedure](#detection-review) |
| [`case-studies/agenttesla/rules/sigma`](../case-studies/agenttesla/rules/sigma/README.md) | Defensive sigma detection artifacts for Agent Tesla. Review documented purpose, scope and validation evidence without running attacks. | [Procedure](#detection-review) |
| [`case-studies/agenttesla/rules/suricata`](../case-studies/agenttesla/rules/suricata/README.md) | Defensive suricata network detection artifacts for Agent Tesla. Review documented purpose, scope and validation evidence without running attacks. | [Procedure](#detection-review) |
| [`case-studies/agenttesla/rules/yara`](../case-studies/agenttesla/rules/yara/README.md) | Defensive yara file detection artifacts for Agent Tesla. Review documented purpose, scope and validation evidence without running attacks. | [Procedure](#detection-review) |
| [`case-studies/gootloader`](../case-studies/gootloader/README.md) | Documented Gootloader research and training case; read its scope, evidence and limitations. | [Procedure](#case-study-review) |
| [`case-studies/gootloader/detections`](../case-studies/gootloader/detections/README.md) | Defensive detection methodology artifacts for Gootloader. Review documented purpose, scope and validation evidence without running attacks. | [Procedure](#detection-review) |
| [`case-studies/gootloader/detections/sigma`](../case-studies/gootloader/detections/sigma/README.md) | Defensive sigma detection artifacts for Gootloader. Review documented purpose, scope and validation evidence without running attacks. | [Procedure](#detection-review) |
| [`case-studies/gootloader/detections/splunk`](../case-studies/gootloader/detections/splunk/README.md) | Defensive splunk analysis artifacts for Gootloader. Review documented purpose, scope and validation evidence without running attacks. | [Procedure](#detection-review) |
| [`case-studies/gootloader/detections/suricata`](../case-studies/gootloader/detections/suricata/README.md) | Defensive suricata network detection artifacts for Gootloader. Review documented purpose, scope and validation evidence without running attacks. | [Procedure](#detection-review) |
| [`case-studies/gootloader/detections/yara`](../case-studies/gootloader/detections/yara/README.md) | Defensive yara file detection artifacts for Gootloader. Review documented purpose, scope and validation evidence without running attacks. | [Procedure](#detection-review) |
| [`case-studies/gootloader/iocs`](../case-studies/gootloader/iocs/README.md) | Recorded indicator data for Gootloader. Indicators are leads to evaluate, not standalone proof of compromise. | [Procedure](#indicator-review) |
| [`case-studies/gootloader/references`](../case-studies/gootloader/references/README.md) | Source context and safety notes for the Gootloader research case. | [Procedure](#case-study-review) |
| [`case-studies/gootloader/reports`](../case-studies/gootloader/reports/README.md) | Recorded findings, conclusions and limitations for the Gootloader case. | [Procedure](#case-study-review) |
| [`case-studies/gootloader/rules`](../case-studies/gootloader/rules/README.md) | Defensive detection rules artifacts for Gootloader. Review documented purpose, scope and validation evidence without running attacks. | [Procedure](#detection-review) |
| [`case-studies/gootloader/rules/sigma`](../case-studies/gootloader/rules/sigma/README.md) | Defensive sigma detection artifacts for Gootloader. Review documented purpose, scope and validation evidence without running attacks. | [Procedure](#detection-review) |
| [`case-studies/gootloader/rules/suricata`](../case-studies/gootloader/rules/suricata/README.md) | Defensive suricata network detection artifacts for Gootloader. Review documented purpose, scope and validation evidence without running attacks. | [Procedure](#detection-review) |
| [`case-studies/gootloader/screenshots`](../case-studies/gootloader/screenshots/README.md) | Historical visual evidence for Gootloader; review in context of the original case. | [Procedure](#visual-review) |
| [`case-studies/lumma-stealer`](../case-studies/lumma-stealer/README.md) | Documented Lumma Stealer research and training case; read its scope, evidence and limitations. | [Procedure](#case-study-review) |
| [`case-studies/lumma-stealer/iocs`](../case-studies/lumma-stealer/iocs/README.md) | Recorded indicator data for Lumma Stealer. Indicators are leads to evaluate, not standalone proof of compromise. | [Procedure](#indicator-review) |
| [`case-studies/lumma-stealer/references`](../case-studies/lumma-stealer/references/README.md) | Source context and safety notes for the Lumma Stealer research case. | [Procedure](#case-study-review) |
| [`case-studies/lumma-stealer/reports`](../case-studies/lumma-stealer/reports/README.md) | Recorded findings, conclusions and limitations for the Lumma Stealer case. | [Procedure](#case-study-review) |
| [`case-studies/lumma-stealer/rules`](../case-studies/lumma-stealer/rules/README.md) | Defensive detection rules artifacts for Lumma Stealer. Review documented purpose, scope and validation evidence without running attacks. | [Procedure](#detection-review) |
| [`case-studies/lumma-stealer/rules/yara`](../case-studies/lumma-stealer/rules/yara/README.md) | Defensive yara file detection artifacts for Lumma Stealer. Review documented purpose, scope and validation evidence without running attacks. | [Procedure](#detection-review) |
| [`case-studies/lumma-stealer/screenshots`](../case-studies/lumma-stealer/screenshots/README.md) | Historical visual evidence for Lumma Stealer; review in context of the original case. | [Procedure](#visual-review) |
| [`case-studies/remcos-hta-cyberchef`](../case-studies/remcos-hta-cyberchef/README.md) | Documented Remcos HTA research and training case; read its scope, evidence and limitations. | [Procedure](#case-study-review) |
| [`case-studies/remcos-hta-cyberchef/iocs`](../case-studies/remcos-hta-cyberchef/iocs/README.md) | Recorded indicator data for Remcos HTA. Indicators are leads to evaluate, not standalone proof of compromise. | [Procedure](#indicator-review) |
| [`case-studies/remcos-hta-cyberchef/reports`](../case-studies/remcos-hta-cyberchef/reports/README.md) | Recorded findings, conclusions and limitations for the Remcos HTA case. | [Procedure](#case-study-review) |
| [`case-studies/remcos`](../case-studies/remcos/README.md) | Documented Remcos RAT research and training case; read its scope, evidence and limitations. | [Procedure](#case-study-review) |
| [`case-studies/remcos/iocs`](../case-studies/remcos/iocs/README.md) | Recorded indicator data for Remcos RAT. Indicators are leads to evaluate, not standalone proof of compromise. | [Procedure](#indicator-review) |
| [`case-studies/remcos/references`](../case-studies/remcos/references/README.md) | Source context and safety notes for the Remcos RAT research case. | [Procedure](#case-study-review) |
| [`case-studies/remcos/reports`](../case-studies/remcos/reports/README.md) | Recorded findings, conclusions and limitations for the Remcos RAT case. | [Procedure](#case-study-review) |
| [`case-studies/remcos/results`](../case-studies/remcos/results/README.md) | Recorded investigation results documented in the Remcos RAT training investigation; interpret these records in their original scope. | [Procedure](#case-study-review) |
| [`case-studies/remcos/results/splunk`](../case-studies/remcos/results/splunk/README.md) | Splunk analysis documented in the Remcos RAT training investigation; interpret these records in their original scope. | [Procedure](#case-study-review) |
| [`case-studies/remcos/results/suricata`](../case-studies/remcos/results/suricata/README.md) | Suricata network detection documented in the Remcos RAT training investigation; interpret these records in their original scope. | [Procedure](#case-study-review) |
| [`case-studies/remcos/results/yara`](../case-studies/remcos/results/yara/README.md) | YARA file detection documented in the Remcos RAT training investigation; interpret these records in their original scope. | [Procedure](#case-study-review) |
| [`case-studies/remcos/results/zeek`](../case-studies/remcos/results/zeek/README.md) | Zeek network evidence documented in the Remcos RAT training investigation; interpret these records in their original scope. | [Procedure](#case-study-review) |
| [`case-studies/remcos/rules`](../case-studies/remcos/rules/README.md) | Defensive detection rules artifacts for Remcos RAT. Review documented purpose, scope and validation evidence without running attacks. | [Procedure](#detection-review) |
| [`case-studies/remcos/rules/sigma`](../case-studies/remcos/rules/sigma/README.md) | Defensive sigma detection artifacts for Remcos RAT. Review documented purpose, scope and validation evidence without running attacks. | [Procedure](#detection-review) |
| [`case-studies/remcos/rules/suricata`](../case-studies/remcos/rules/suricata/README.md) | Defensive suricata network detection artifacts for Remcos RAT. Review documented purpose, scope and validation evidence without running attacks. | [Procedure](#detection-review) |
| [`case-studies/remcos/rules/yara`](../case-studies/remcos/rules/yara/README.md) | Defensive yara file detection artifacts for Remcos RAT. Review documented purpose, scope and validation evidence without running attacks. | [Procedure](#detection-review) |
| [`case-studies/turla-neuron`](../case-studies/turla-neuron/README.md) | Documented Turla Neuron research and training case; read its scope, evidence and limitations. | [Procedure](#case-study-review) |
| [`case-studies/turla-neuron/detections`](../case-studies/turla-neuron/detections/README.md) | Defensive detection methodology artifacts for Turla Neuron. Review documented purpose, scope and validation evidence without running attacks. | [Procedure](#detection-review) |
| [`case-studies/turla-neuron/detections/sigma`](../case-studies/turla-neuron/detections/sigma/README.md) | Defensive sigma detection artifacts for Turla Neuron. Review documented purpose, scope and validation evidence without running attacks. | [Procedure](#detection-review) |
| [`case-studies/turla-neuron/detections/soar`](../case-studies/turla-neuron/detections/soar/README.md) | Defensive response workflow design artifacts for Turla Neuron. Review documented purpose, scope and validation evidence without running attacks. | [Procedure](#detection-review) |
| [`case-studies/turla-neuron/detections/threat-hunting`](../case-studies/turla-neuron/detections/threat-hunting/README.md) | Defensive threat hunt documentation artifacts for Turla Neuron. Review documented purpose, scope and validation evidence without running attacks. | [Procedure](#detection-review) |
| [`case-studies/turla-neuron/detections/yara`](../case-studies/turla-neuron/detections/yara/README.md) | Defensive yara file detection artifacts for Turla Neuron. Review documented purpose, scope and validation evidence without running attacks. | [Procedure](#detection-review) |
| [`case-studies/turla-neuron/iocs`](../case-studies/turla-neuron/iocs/README.md) | Recorded indicator data for Turla Neuron. Indicators are leads to evaluate, not standalone proof of compromise. | [Procedure](#indicator-review) |
| [`case-studies/turla-neuron/mitre-attack`](../case-studies/turla-neuron/mitre-attack/README.md) | Defensive mitre att&ck mapping artifacts for Turla Neuron. Review documented purpose, scope and validation evidence without running attacks. | [Procedure](#detection-review) |
| [`case-studies/turla-neuron/references`](../case-studies/turla-neuron/references/README.md) | Source context and safety notes for the Turla Neuron research case. | [Procedure](#case-study-review) |
| [`case-studies/turla-neuron/reports`](../case-studies/turla-neuron/reports/README.md) | Recorded findings, conclusions and limitations for the Turla Neuron case. | [Procedure](#case-study-review) |
| [`case-studies/turla-neuron/results`](../case-studies/turla-neuron/results/README.md) | Recorded investigation results documented in the Turla Neuron training investigation; interpret these records in their original scope. | [Procedure](#case-study-review) |
| [`case-studies/turla-neuron/results/dnspy`](../case-studies/turla-neuron/results/dnspy/README.md) | dnSpy analysis documented in the Turla Neuron training investigation; interpret these records in their original scope. | [Procedure](#case-study-review) |
| [`case-studies/turla-neuron/results/dynamic`](../case-studies/turla-neuron/results/dynamic/README.md) | Dynamic analysis results documented in the Turla Neuron training investigation; interpret these records in their original scope. | [Procedure](#case-study-review) |
| [`case-studies/turla-neuron/results/network`](../case-studies/turla-neuron/results/network/README.md) | Network evidence documented in the Turla Neuron training investigation; interpret these records in their original scope. | [Procedure](#case-study-review) |
| [`case-studies/turla-neuron/results/noriben`](../case-studies/turla-neuron/results/noriben/README.md) | Noriben activity evidence documented in the Turla Neuron training investigation; interpret these records in their original scope. | [Procedure](#case-study-review) |
| [`case-studies/turla-neuron/results/procmon`](../case-studies/turla-neuron/results/procmon/README.md) | Process Monitor evidence documented in the Turla Neuron training investigation; interpret these records in their original scope. | [Procedure](#case-study-review) |
| [`case-studies/turla-neuron/results/reverse-engineering`](../case-studies/turla-neuron/results/reverse-engineering/README.md) | Reverse-engineering results documented in the Turla Neuron training investigation; interpret these records in their original scope. | [Procedure](#case-study-review) |
| [`case-studies/turla-neuron/results/static`](../case-studies/turla-neuron/results/static/README.md) | Static analysis results documented in the Turla Neuron training investigation; interpret these records in their original scope. | [Procedure](#case-study-review) |
| [`case-studies/turla-neuron/screenshots`](../case-studies/turla-neuron/screenshots/README.md) | Historical visual evidence for Turla Neuron; review in context of the original case. | [Procedure](#visual-review) |
| [`case-studies/turla-neuron/scripts`](../case-studies/turla-neuron/scripts/README.md) | Historical Turla Neuron helpers retained as research artifacts. Reviewing this folder does not require executing them. | [Procedure](#case-study-review) |

### docs

| Folder | Purpose | Review steps |
| --- | --- | --- |
| [`docs`](../docs/README.md) | Current procedures and references for reviewers, analysts and authorized lab owners. | [Procedure](#documentation-review) |
| [`docs/evidence`](../docs/evidence/README.md) | Recorded security-monitoring artifacts from the documented lab, not evidence of current cluster health. | [Procedure](#triage-and-evidence) |
| [`docs/examples`](../docs/examples/README.md) | Browser-readable IR summary and original generated report paired with a supplied alert. | [Procedure](#triage-and-evidence) |
| [`docs/reference`](reference/README.md) | Historical cloud owner notes; not required for reviewer tasks. | [Procedure](#documentation-review) |
| [`docs/threat-hunts`](../docs/threat-hunts/README.md) | Intelligence-informed, scoped investigation procedures and analyst decision criteria. | [Procedure](#documentation-review) |

### evaluation

| Folder | Purpose | Review steps |
| --- | --- | --- |
| [`evaluation`](../evaluation/README.md) | Controlled scenarios and reporting checks. | [Procedure](#test-and-evaluation) |
| [`evaluation/fixtures`](../evaluation/fixtures/README.md) | Synthetic maintenance and incomplete-context scenario inputs. | [Procedure](#test-and-evaluation) |

### falco

| Folder | Purpose | Review steps |
| --- | --- | --- |
| [`falco`](../falco/README.md) | Monitoring configuration and detection rules for the historical Kubernetes lab. | [Procedure](#cloud-and-runtime-review) |
| [`falco/helm`](../falco/helm/README.md) | Helm values for the documented runtime monitoring installation. | [Procedure](#cloud-and-runtime-review) |
| [`falco/rules`](../falco/rules/README.md) | Custom rules used to identify relevant runtime activity; alerts still require analyst review. | [Procedure](#detection-review) |

### img

| Folder | Purpose | Review steps |
| --- | --- | --- |
| [`img`](../img/README.md) | Architecture diagrams and historical screenshots. | [Procedure](#visual-review) |
| [`img/agenttesla`](../img/agenttesla/README.md) | Historical network and investigation screenshots for the Agent Tesla case. | [Procedure](#visual-review) |
| [`img/aiagent`](../img/aiagent/README.md) | Architecture, demo, validation screenshots and historical runtime evidence. | [Procedure](#visual-review) |
| [`img/remcos`](../img/remcos/README.md) | Historical investigation screenshots and visual results for Remcos. | [Procedure](#visual-review) |
| [`img/remcos/cyberchef-analysis`](../img/remcos/cyberchef-analysis/README.md) | Historical visual records of the case-study analysis. | [Procedure](#visual-review) |
| [`img/remcos/threat-hunting-dashboard`](../img/remcos/threat-hunting-dashboard/README.md) | Historical screenshots documenting the case-study security dashboard. | [Procedure](#visual-review) |

### k8s

| Folder | Purpose | Review steps |
| --- | --- | --- |
| [`k8s`](../k8s/README.md) | Kubernetes workload configuration for the documented lab. | [Procedure](#cloud-and-runtime-review) |
| [`k8s/ai-triage`](../k8s/ai-triage/README.md) | Kubernetes deployment manifest for the triage workload. | [Procedure](#cloud-and-runtime-review) |

### scripts

| Folder | Purpose | Review steps |
| --- | --- | --- |
| [`scripts`](../scripts/README.md) | Historical installation and validation helpers; inspect as references only. | [Procedure](#cloud-and-runtime-review) |

### src

| Folder | Purpose | Review steps |
| --- | --- | --- |
| [`src`](../src/README.md) | Original architecture, milestones, controls and lessons learned. | [Procedure](#documentation-review) |

### terraform

| Folder | Purpose | Review steps |
| --- | --- | --- |
| [`terraform`](../terraform/README.md) | Terraform definitions for the backend and EKS foundation. | [Procedure](#cloud-and-runtime-review) |
| [`terraform/backend`](../terraform/backend/README.md) | Configuration for storing and coordinating infrastructure state. | [Procedure](#cloud-and-runtime-review) |
| [`terraform/eks`](../terraform/eks/README.md) | Definitions for networking, cluster and worker infrastructure. | [Procedure](#cloud-and-runtime-review) |

### tests

| Folder | Purpose | Review steps |
| --- | --- | --- |
| [`tests`](../tests/README.md) | Repeatable local reporting checks and test artifacts. | [Procedure](#test-and-evaluation) |

[Return to repository overview](../README.md)
