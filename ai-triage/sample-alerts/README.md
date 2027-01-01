# Sample Security Alerts

Three original Falco-style JSON training records are preserved unchanged so that analysts can verify the exact source evidence. No event simulation, AWS deployment or malware execution is needed.

## Start here

| Sample | What it reports | ATT&CK review |
|---|---|---|
| [Container shell](terminal-shell-t1059.json) | A shell process reported inside an example workload. | [T1059](https://attack.mitre.org/techniques/T1059/) source tag; authorization not established. |
| [Suspicious exec activity](suspicious-exec.json) | Interactive-shell-like activity in a staging workload. | T1059 source tag; [T1609](https://attack.mitre.org/techniques/T1609/) is a separate potential mapping only if independent administrative-access evidence supports it. |
| [Configuration-directory write](write-under-etc-t1037.json) | A reported file write under a configuration directory. | [T1037](https://attack.mitre.org/techniques/T1037/) candidate source tag; a write alone does not establish persistence. |
| [Additional synthetic credential context](../../evaluation/fixtures/credential-alert-context.json) | Inert training metadata, without executable commands or credential data. | [T1003](https://attack.mitre.org/techniques/T1003/) source tag; successful credential theft is not established. |

The triage engine also recognizes [T1078](https://attack.mitre.org/techniques/T1078/) if supplied by a source tag, with identity and authorization verification required. A source tag or keyword is not a confirmed ATT&CK technique. Unsupported or conflicting mappings remain marked for analyst review.

## Local review steps

1. Read the JSON and preserve the original.
2. Run local read-only triage from the repository root:

   ```bash
   python3 ai-triage/triage.py --no-report
   ```

3. Compare the source fields, SHA-256 fingerprint, candidate mappings and evidence gaps with the generated report.

The separate fourth credential-context scenario can be reviewed without changing the three defaults:

```bash
python3 ai-triage/triage.py --no-report evaluation/fixtures/credential-alert-context.json
```

[Incident response summaries](../reports/README.md) · [Reviewer guide](../../docs/tester-guide.md) · [Detection evaluation](../../docs/detection-evaluation-matrix.md)
