# Software Supply Chain Security

Supply chain security means checking the code, dependencies and container image before releasing software.

| Check | Simple explanation |
|---|---|
| CodeQL | Looks for insecure patterns in source code. |
| Trivy filesystem scan | Checks files and dependencies for configured vulnerabilities. |
| SBOM | A Software Bill of Materials lists the software components in CycloneDX format. |
| Trivy image scan | Checks the exact container image built by the pipeline. |
| Release gate | Publishing a scanned image to AWS is a separate manual step. |

## Review steps

1. Open the [GitHub workflow files](../.github/workflows/) and identify the security and build checks.
2. Review the Actions results for your chosen commit. Record the scan settings, outcome and any skipped jobs.
3. Check the available SBOM and scan evidence; if an artifact is unavailable, record the limitation.

A passing scan means the configured checks passed, not that the software is free of all vulnerabilities. High/critical scans use an ignore-unfixed setting; review scope and exceptions before drawing conclusions.

[DevSecOps pipeline](devsecops-security-automation.md) · [Complete local reviewer guide](portfolio-guide.md)
