# Detection Evaluation Matrix

**Validation date:** December 31, 2026 (Hawaii time)  
**Scope:** Offline, rule-based alert-to-report processing in a completed EKS portfolio lab. No live AWS resources or security actions were used for this evaluation.

## What these results mean

The three scenario checks passed on December 31, 2026. They check whether a report preserves evidence, marks missing information, and leaves decisions to a human reviewer. This evaluates a deterministic reporting workflow; it does not measure detector precision, recall, exploit detection, AI-model accuracy, compromise, or production response time.

## Scenario results

| ID | Known lab context | Input | Expected output | Observed output | Result |
| --- | --- | --- | --- | --- | --- |
| E01 | Synthetic expected maintenance; the operator still needs to verify authorization | [Maintenance fixture](../evaluation/fixtures/expected-maintenance.json) | Preserve the staging workload and reported user; no inferred ATT&CK mapping; pending analyst review | Namespace `demo-staging`, user `lab-operator`, technique `Unknown`; report requests verification of the activity owner and maintenance window | PASS |
| E02 | Existing suspicious container-activity lab example; an alert alone is not proof of compromise | [Included sample alert](../ai-triage/sample-alerts/terminal-shell-t1059.json) | Preserve alert ID, source priority, image and candidate ATT&CK tag; no confirmed incident | Alert ID `falco-alert-terminal-shell-t1059`, priority `WARNING`, image repository `example/checkout-api`, candidate T1059; pending analyst review | PASS |
| E03 | Synthetic alert missing key workload metadata | [Incomplete-context fixture](../evaluation/fixtures/incomplete-context.json) | Mark unprovided workload, user, and parent fields; no fabricated mapping or disposition | Missing namespace, pod, image, container, reported user and parent are labeled `Not provided`; technique `Unknown`; pending analyst review | PASS |

The expected-maintenance label is known from the synthetic scenario description, not inferred by the script. The triage helper intentionally does not classify an alert as safe or malicious based on sparse context. In all three cases, the report records that the script has not contained, restarted or deployed any workload.

## Step-by-step local checks

**Step 1:** Open your local checkout and verify Python 3.12 as shown in the [reviewer guide](tester-guide.md). Then run the evaluation tests from the repository root:

```bash
python3 -m unittest discover -s tests -p 'test_evaluation_matrix.py' -v
```

Observed result: **3 tests passed** (E01, E02, E03).

**Step 2:** Run the additional five reviewer workflow checks:

```bash
python3 -m unittest discover -s tests -p 'test_reviewer_workflow.py' -v
```

**Step 3:** Review output from the three sample records without writing reports:

```bash
python3 ai-triage/triage.py --no-report evaluation/fixtures/expected-maintenance.json ai-triage/sample-alerts/terminal-shell-t1059.json evaluation/fixtures/incomplete-context.json
```

All examples are sanitized portfolio data; do not run any commands described inside telemetry.

## Reviewer feedback

- What context would make an alert more actionable for your team?
- Is the distinction between source priority, observed facts and analyst disposition clear?
- What independent evidence would support a final decision?
- Are the next steps and human ownership appropriate?

See the [five-minute reviewer guide](tester-guide.md) for the feedback workflow.

## Additional triage regression coverage (unreleased)

The refined triage changes add 26 local checks for literal evidence formatting, long-rule handling, complete source-tag retention, mapping warnings, explicit timezones and timestamp disagreements, file fingerprints, training-label provenance, non-regular/malformed/oversized inputs, independent batch processing and IR summary structure. An additional [synthetic credential-context record](../evaluation/fixtures/credential-alert-context.json) checks that T1003 remains a candidate and that the report does not infer successful credential theft. These are checks of the reporting workflow, not measurements of sensor detection accuracy. The three v0.1.0 evaluation results above remain unchanged.

To run the additional checks from the repository root:

```bash
python3 -m unittest discover -s tests -p 'test_evidence_formatting.py' -v
```
