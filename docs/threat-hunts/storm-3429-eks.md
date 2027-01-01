# Storm-3429 | Amazon EKS Proactive Threat Hunt

[Return to platform README](../../README.md#current-threat-hunt-storm-3429-kubernetes-extension)

**Hunt ID:** STORM-3429-EKS-001  
**Author:** James Banday  
**Status:** Procedure prepared; hunt not yet conducted  
**Estimated time:** 45–60 minutes offline; additional time for optional cloud investigation

**Beginner quick start:** Read the scope below, use a supplied sample alert, compare the original evidence with the [formatted incident response summary](../examples/terminal-shell-review.md), and record your outcome as confirmed, ruled out or inconclusive. Do not assume the historical threat intelligence establishes a new EKS incident. The detailed numbered steps below explain how to review evidence and document limitations.

## Incident Response Summary

**Category:** [CAT 0: Training and Exercises](https://www.jcs.mil/Portals/36/Documents/Library/Manuals/m651001.pdf#page=51), used as a training label only. [CAT 9: Explained Anomaly (Event)](https://www.jcs.mil/Portals/36/Documents/Library/Manuals/m651001.pdf#page=53) is an illustrative disposition only if further investigation establishes non-malicious activity and no other category applies. No production incident, incident severity or threat-actor attribution has been confirmed.

**Summary:** On **December 31, 2026 at 2:44:55 PM HST (January 1, 2027 at 00:44:55 UTC)**, the Storm-3429 EKS follow-on hunt procedure was [first committed](https://github.com/jbanday808/ai-powered-threat-detection-platform/commit/c04f5e19045847fa2c74976d074b7e9b68e3b437) for authorized training. It follows the [completed Microsoft cloud investigation](https://github.com/jbanday808/apt-threat-hunting-public/blob/main/incident-response/storm-3429/incident-report.md) on **December 24, 2026, 12:29–13:26 HST (22:29–23:26 UTC)**, which found zero matches for 26 published IP indicators across 17,023 Microsoft Graph records; missing sign-in IP data made that assessment inconclusive. The planned EKS hunt will examine unexpected container shell activity using local rule-based triage and approved existing telemetry. No EKS investigation findings or compromise have been confirmed. **CAT 0: Training and Exercises.**

**What is an incident report?** A written record of a cybersecurity investigation, its supporting evidence and the next action. A training report must not be presented as a confirmed production incident.

**How to read the results:** A finding describes what the available records showed. A limitation describes what could not be established. For example, a container shell alert does not prove that an attacker gained access.

## The 5 Ws

- **Who:** Cyber Threat Hunter, conducting authorized training; no adversary identified in EKS.
- **What:** Assess unexpected container shell activity and whether the available evidence supports unauthorized access.
- **When:** EKS procedure first documented December 31, 2026 at 2:44:55 PM HST (January 1, 2027 at 00:44:55 UTC); actual EKS hunt start/end not yet recorded. The earlier Microsoft hunt was December 24, 2026, 12:29–13:26 HST (22:29–23:26 UTC). The included sample alert predates the December campaign report.
- **Where:** Offline portfolio lab; an existing authorized Amazon EKS environment is optional. No live cluster is assumed.
- **Why:** Determine whether the evidence supports the hypothesis of unauthorized container access and practice an evidence-led incident response workflow.

## Evidence and limitations

| Check | What is available | What remains unknown |
|---|---|---|
| Threat intelligence | Microsoft reported AKS administrator credential retrieval in affected environments. | No confirmed Storm-3429 container shell activity or EKS compromise. |
| Runtime alert | Bundled shell sample, alert ID `falco-alert-terminal-shell-t1059`, source priority WARNING. | Initiating identity, authorization and compromise are not established. |
| Triage | Local Python reporting and candidate ATT&CK mapping (T1059 for the sample). | A generated draft is not independent evidence; no new hunt results recorded. |
| Maintenance and incomplete context | Two separate offline evaluation fixtures. | They are not related campaign events or proof of live activity. |
| Kubernetes audit, GuardDuty and CloudTrail | Optional sources in an existing authorized lab. | Coverage, findings and activity are not assessed until the hunt is conducted. |

See the [step-by-step hunt procedure](#1-understand-the-threat-and-objective) below. No cloud deployment, containment or remediation has been performed for this planned hunt.

**Disposition:** **NOT STARTED** — procedure prepared. The supplied shell example alone supports an **INCONCLUSIVE** assessment; the actual hunt outcome must be recorded after review. CAT 9 is not assigned because the EKS hunt has not yet been conducted. Confirmed local ATT&CK techniques: none.

**Next action:** Complete the offline review, preserve original evidence, document gaps and record the actual findings. Correlate authorized existing telemetry if available; escalate confirmed unauthorized activity through approved incident response procedures.

**Handoff:** “Storm-3429 EKS follow-on hunt prepared. The sample alert illustrates possible shell activity but does not confirm unauthorized access. Live evidence and authorization must be verified before assigning an incident outcome.”

[Original Storm-3429 IR report](https://github.com/jbanday808/apt-threat-hunting-public/blob/main/incident-response/storm-3429/incident-report.md#the-5-ws) · [EKS example IR summary](../examples/terminal-shell-review.md) · [Response guide](../cloud-incident-response.md)

## 1. Understand the threat and objective

Proactive threat hunting means actively looking for signs of a security problem rather than waiting for an alert. Kubernetes manages applications running in containers. A shell is a text-based interface that can be used to run commands inside a container; authorized administrators may use one for troubleshooting.

On December 22, 2026, [Microsoft reported Storm-3429](https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/), an emerging threat-activity cluster that obtained Azure Kubernetes Service (AKS) administrator credentials in some affected environments. Microsoft did not establish that the actor opened a container shell. This exercise investigates a possible follow-on behavior in Amazon EKS; it does not claim the original incident involved EKS.

The [completed December 24 Microsoft cloud hunt](https://github.com/jbanday808/apt-threat-hunting-public/tree/main/threat-hunt/storm-3429) found zero exact indicator matches across 17,023 Microsoft Graph records and remained inconclusive due to gaps in available evidence. That case remains separate from this investigation.

**Hypothesis:** Unauthorized use of a Kubernetes identity may be associated with unexpected container shell activity.

**Questions:** Which workload was affected? Which user or identity performed the action? Was it approved? Can a second source corroborate the event? Is the available evidence sufficient to decide?

## 2. Choose and record the scope

| Path | Requirements | What it can establish |
| --- | --- | --- |
| A — offline training (recommended first) | Git, Python 3.12, Bash, bundled examples; no AWS account | How the platform handles evidence, uncertainty and reports |
| B — optional live investigation | Existing personal or explicitly authorized EKS lab; approved read-only access to existing telemetry | Observed activity in a specific lab and time window |

Record the analyst, date, hunt ID, path, UTC start/end and evidence sources. For path A, note that the supplied examples have different historical timestamps, do not describe one coherent incident, and are not Storm-3429 telemetry. For path B, use a defined UTC window such as the preceding 24 hours, then correlate any observations with approved change records.

Only review authorized records. Do not run commands contained in alerts, deploy workloads, generate attack activity, retrieve credentials, or change security settings during this exercise. No AWS provisioning is needed. Existing AWS resources and log queries may incur charges.

### Tools in plain language

| Tool | Role |
| --- | --- |
| Falco | Records unusual activity in running containers. |
| EKS audit logs | Record requests made to the Kubernetes control plane, including the requesting identity where logged. |
| GuardDuty | AWS security service that reports potentially suspicious activity and monitoring coverage. |
| CloudTrail | Records AWS management activity; it does not replace Kubernetes audit logs. |
| Python triage | Turns supported Falco-style JSON into a draft report using deterministic rules. Model-backed enrichment is planned. |
| MITRE ATT&CK | Common vocabulary for describing possible adversary behaviors. |

## 3. Prepare the offline workspace

Run the following in a Kali Linux or comparable Bash terminal. Use a new workspace for each run so evidence from separate investigations does not mix. If it already exists, choose a different directory name.

**Command 1 — Create the local workspace.**

```bash
mkdir -p ~/Threat-Hunts/STORM-3429-EKS-001/{evidence/raw,evidence/triage,reports,screenshots}
```

**Command 2 — Enter the indicated folder.**

```bash
cd ~/Threat-Hunts/STORM-3429-EKS-001
```

**Command 3 — Clone the selected release.**

```bash
git clone --branch v0.1.0 --single-branch https://github.com/jbanday808/ai-powered-threat-detection-platform.git platform
```

**Command 4 — Enter the indicated folder.**

```bash
cd platform
```

**Command 5 — Verify Python.**

```bash
python3 --version
```

**Command 6 — Verify the release tag.**

```bash
git describe --tags --exact-match
```

**Command 7 — Record the commit.**

```bash
git rev-parse HEAD
```

**What this does:** Creates separate evidence and report folders and obtains a stable, published platform release. Keep all subsequent commands in the `platform` directory unless stated otherwise.

**Expected:** The tag is `v0.1.0`; save the actual Python version and commit SHA. If working from an existing checkout, verify the release before using it.

Screenshot: `01_lab_setup.png`.

## 4. Preserve and verify original evidence

**Command 1 — Preserve the source file.**

```bash
cp ai-triage/sample-alerts/terminal-shell-t1059.json ../evidence/raw/
```

**Command 2 — Preserve the source file.**

```bash
cp evaluation/fixtures/expected-maintenance.json ../evidence/raw/
```

**Command 3 — Preserve the source file.**

```bash
cp evaluation/fixtures/incomplete-context.json ../evidence/raw/
```

**Command 4 — Create and verify the evidence checksum manifest.**

```bash
(cd ../evidence/raw && sha256sum *.json > ../SHA256SUMS.txt && sha256sum -c ../SHA256SUMS.txt)
```

**What this does:** Copies three examples without modifying their originals. A SHA-256 fingerprint verifies that a copied file has not changed since hashing; it does not prove the recorded activity was genuine or authorized.

**Expected:** Three `OK` results. Stop and resolve an integrity mismatch before analysis. Keep the original JSON and checksum manifest separate from derived reports.

Screenshot: `02_evidence_integrity.png`.

## 5. Examine the raw alert

```bash
python3 -m json.tool ../evidence/raw/terminal-shell-t1059.json
```

**What this does:** Displays the original alert in readable form. Record what it says before drawing conclusions.

| Field | Expected sample value |
| --- | --- |
| Event ID | falco-alert-terminal-shell-t1059 |
| Event time (UTC) | 2026-06-17 15:10:22 |
| Rule | AI Shell Spawned Inside Container |
| Source priority | WARNING |
| Namespace | production |
| Pod | checkout-api-6f7c9d9f9d-2k7mx |
| Container image | example/checkout-api:1.4.2 |
| Reported process user | root |
| Command evidence (text only) | sh |
| Parent process | containerd-shim |
| Candidate ATT&CK technique | T1059 |

The namespace named production is part of a supplied portfolio fixture, not a live production workload. The recorded container user is not necessarily the person or cloud identity that initiated the session. Container root does not establish host root. The event time also predates the December campaign report.

Screenshot: `03_raw_falco_alert.png`.

## 6. Run platform-assisted triage

**Command 1 — Make pipeline errors visible.**

```bash
set -o pipefail
```

**Command 2 — Review the alert without writing a report.**

```bash
python3 ai-triage/triage.py --no-report ../evidence/raw/terminal-shell-t1059.json | tee ../evidence/triage/terminal-shell.txt
```

**What this does:** Summarizes the source alert and prepares analyst recommendations without writing an incident report or changing cloud resources.

**Review:** Compare alert ID, time, namespace, pod, image, reported user and parent process with the original record. Treat source severity as an alert priority, not confirmed incident severity. Note any display discrepancy and refer to original JSON for literal evidence.

**Expected:** Candidate T1059 and pending human review. This alert alone cannot prove compromise.

Screenshot: `04_triage_output.png`.

## 7. Compare maintenance and incomplete evidence

**Command 1 — Review the alert without writing a report.**

```bash
python3 ai-triage/triage.py --no-report ../evidence/raw/expected-maintenance.json | tee ../evidence/triage/expected-maintenance.txt
```

**Command 2 — Review the alert without writing a report.**

```bash
python3 ai-triage/triage.py --no-report ../evidence/raw/incomplete-context.json | tee ../evidence/triage/incomplete-context.txt
```

| Example | What to check | Decision |
| --- | --- | --- |
| Expected maintenance | Staging workload and reported lab operator; no supported technique mapping | Verify the maintenance record before marking explained |
| Incomplete context | Missing workload, image and user details are labeled unavailable | Inconclusive |
| Suspicious shell | Original runtime alert and candidate technique | Inconclusive pending independent evidence |

These examples are separate test scenarios, not related events. Do not combine them into a campaign timeline or interpret known synthetic maintenance as proof of authorization in a live system.

Screenshots: `05_maintenance_review.png`, `06_incomplete_context.png`.

## 8. Validate the platform's reporting behavior

**Command 1 — Run the specified local test suite.**

```bash
python3 -m unittest discover -s tests -p 'test_evaluation_matrix.py' -v
```

**Command 2 — Run the specified local test suite.**

```bash
python3 -m unittest discover -s tests -p 'test_reviewer_workflow.py' -v
```

**Expected:** Three evaluation checks and five reviewer checks pass on the published release. Record your actual results and any failures. These tests validate the reporting workflow, not real-world detection accuracy or attribution.

See [Detection Evaluation Matrix](../detection-evaluation-matrix.md).

Screenshot: `07_evaluation_tests.png`.

## 9. Generate and review draft incident reports

**Command 1 — Generate local triage output.**

```bash
python3 ai-triage/triage.py --report-dir ../reports ../evidence/raw/terminal-shell-t1059.json
```

**Command 2 — Generate local triage output.**

```bash
python3 ai-triage/triage.py --report-dir ../reports ../evidence/raw/expected-maintenance.json ../evidence/raw/incomplete-context.json
```

**Command 3 — List the relevant files.**

```bash
ls -lh ../reports
```

**Expected:** Three new timestamped Markdown reports in the separate reports folder. Each is a draft for analyst review, derived from the same input JSON rather than an independent source of corroboration. Open each report using a text editor and match it to its source alert ID. Confirm what evidence is recorded, what is missing and which recommendations are appropriate.

Screenshot: `08_draft_incident_reports.png`.

## 10. Optional: investigate existing AWS lab telemetry

Skip this step if an authorized cluster is unavailable. Record those evidence sources as unavailable and continue to Step 11.

1. **Scope and log coverage:** In the AWS console, select the authorized account and Region, open Amazon EKS, and select the existing cluster. Record its name privately, the UTC window and whether audit logging was enabled during that window. Record GuardDuty Runtime Monitoring coverage. If coverage is missing, document it; do not enable new services as part of the hunt.
2. **Falco:** Open or request existing Falco alerts from the authorized lab's logging destination. Look for unexpected shell/process activity during the window. Save the original approved export privately and record time, namespace, pod, container ID, image, user and rule. For compatible sanitized single-object Falco JSON only, run the same local triage workflow from Step 6. Do not pass GuardDuty or CloudTrail records directly to the Falco-specific parser.
3. **EKS audit:** In CloudWatch Logs Insights, select the cluster's existing control-plane log group (normally `/aws/eks/<cluster-name>/cluster`) and the chosen UTC time window. Run this read-only search to confirm whether audit records exist:

   ```text
   filter @logStream like /kube-apiserver-audit/
   | stats count() as auditRecords, min(@timestamp) as earliest, max(@timestamp) as latest
   ```

   Then review existing audit events related to container administrative shell sessions with this sample read-only query:

   ```text
   fields @timestamp, auditID, stage, user.username, verb, objectRef.namespace, objectRef.name, responseStatus.code
   | filter @logStream like /kube-apiserver-audit/
   | filter objectRef.resource = "pods" and objectRef.subresource = "exec"
   | sort @timestamp desc
   | limit 100
   ```

   Review the requesting identity, workload and status with the authorized change record. Inspect the individual record privately when needed; the result is capped at 100 rows, not a total count. Audit stages can repeat an action; use the audit ID to avoid double-counting. A successful access request alone is not confirmation of an unauthorized action. Audit visibility depends on logging policy and retention. A missing match is not a clean result if fields are absent or the search window is incomplete.
4. **GuardDuty:** In the same Region, open GuardDuty and the Findings view. Review existing findings for the cluster and window. Record finding ID, type, time, affected resource and source severity. Note monitoring health. An empty finding list does not establish absence of threats.
5. **CloudTrail:** Open Event history for the same Region and period. Review AWS management events relevant to the owned EKS environment and compare the recorded identity, operation, affected resource and time against approved activity. CloudTrail Event history contains recent management events, not all workload or Kubernetes API events.
6. **Preserve live evidence:** Export only permitted records to a separate private folder, hash those files and record the exact query and UTC interval. Do not mix them with the bundled examples. Do not publish raw credentials, account IDs, private addresses, user identities or customer data. Record counts and coverage rather than uploading sensitive logs.

Screenshots (sanitized): `09_eks_scope.png`, `10_coverage.png`, `11_falco_review.png`, `12_audit_review.png`, `13_guardduty_review.png`, `14_cloudtrail_review.png`.

AWS references: [EKS control-plane logs](https://docs.aws.amazon.com/eks/latest/userguide/control-plane-logs.html) · [EKS auditing guidance](https://docs.aws.amazon.com/eks/latest/best-practices/auditing-and-logging.html) · [CloudWatch field discovery](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CWL_AnalyzeLogData-discoverable-fields.html) · [GuardDuty coverage](https://docs.aws.amazon.com/guardduty/latest/ug/runtime-monitoring-after-configuration.html) · [CloudTrail Event history](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html).

## 11. Correlate evidence and map ATT&CK

Fill in an investigation worksheet for each relevant observation. For an offline-only run, do not invent audit log, GuardDuty, or CloudTrail results.

| Source | Question | Result / evidence reference |
| --- | --- | --- |
| Runtime alert | Which process and workload were observed? | Enter actual event ID and UTC time |
| Kubernetes audit | Which principal requested the action? | Enter audit ID, or unavailable |
| GuardDuty | Any independent related finding? | Enter finding ID, count, or unavailable |
| CloudTrail | Any relevant AWS management-plane activity? | Enter event ID, or unavailable |
| Change record / workload owner | Was the activity expected and approved? | Enter verified record, or unavailable |

Use UTC time, workload identifiers and corroborating evidence to connect related events. Do not infer an identity from a process username or assume two events are related because they occurred close together.

| Candidate technique | Apply only if evidence supports it |
| --- | --- |
| [T1059 — Command and Scripting Interpreter](https://attack.mitre.org/techniques/T1059/) | Observed shell or interpreter activity; candidate only for the supplied shell record. |
| [T1609 — Container Administration Command](https://attack.mitre.org/techniques/T1609/) | Corroborated unauthorized container administrative activity. |
| [T1078 — Valid Accounts](https://attack.mitre.org/techniques/T1078/) | Evidence of account or identity misuse, not merely a successful sign-in. |

## 12. Determine the outcome and response

| Outcome | Evidence standard |
| --- | --- |
| TRUE | Corroborated evidence confirms unauthorized activity within scope. |
| FALSE / not supported | Adequate coverage and verified evidence explain the activity or do not support the hypothesis for the reviewed period. This is not proof of universal safety. |
| INCONCLUSIVE | Key evidence or coverage is missing, so the hypothesis cannot be resolved. |

The bundled shell alert supports an investigation but not a verified unauthorized action. The defensible offline result is inconclusive for that scenario. A live outcome must be determined from actual records rather than predetermined.

If evidence confirms unauthorized activity, preserve records and escalate through the approved incident response process. Any containment, credential rotation, workload restart, or recovery must be authorized by the incident/workload owner. If inconclusive, document the missing data and what authorized follow-up would resolve it. No automated response is performed by this platform.

Screenshot: `15_hunt_assessment.png`.

## 13. Complete the final analyst report

Create a Markdown report in your local reports folder:

```bash
nano ../reports/storm-3429-eks-hunt-report.md
```

Use the [Incident Response Summary](#incident-response-summary) and [5 Ws](#the-5-ws) above as the format. Replace planned or unknown values only with verified findings from your actual investigation. Include the following fields:

- Hunt ID, analyst, date, chosen path and UTC investigation window.
- Executive summary and hunt hypothesis.
- Source references, evidence provenance, checksum manifest, record counts and monitoring coverage.
- Observations and analyst-validated timeline (only related events).
- ATT&CK mappings with supporting evidence and confidence.
- TRUE / FALSE / INCONCLUSIVE outcome with rationale.
- Evidence limitations, recommended follow-up and any separately approved response.
- Lessons learned and detection/reporting improvements.

Recheck the original evidence:

```bash
(cd ../evidence/raw && sha256sum -c ../SHA256SUMS.txt)
```

Screenshot: `16_final_report.png`.

## 14. Completion checklist and troubleshooting

- [ ] Authorized scope and fixed UTC window documented.
- [ ] Original source files preserved and hashes verified.
- [ ] Triage reports compared with original data.
- [ ] Expected maintenance and incomplete contexts evaluated.
- [ ] Actual test results recorded.
- [ ] Live monitoring coverage and limitations recorded if applicable.
- [ ] ATT&CK mappings and outcome supported by evidence.
- [ ] Screenshots sanitized; private logs and secrets excluded from public GitHub.
- [ ] Final analyst report saved.

| Problem | Resolution |
| --- | --- |
| Repository already exists in workspace | Use a fresh run folder or verify existing checkout's version. |
| Python or Git not found | Install from your approved package source; verify versions and retry. |
| JSON file not found | Confirm current directory is the platform root and copied filenames match Step 4. |
| Report missing | Review terminal errors; check the report directory and available write permission. |
| Query shows no rows | Verify scope, window, logging coverage, field availability and retention before interpreting. |
| Permission denied in AWS | Stop and request authorized read-only access; do not bypass access controls. |

**Portfolio note:** This guide is a procedure, not a completed threat hunt. Publish only sanitized, actually observed results. Keep the original Storm-3429 Microsoft cloud case and this AWS training extension clearly distinguished.

[Return to platform README](../../README.md)
