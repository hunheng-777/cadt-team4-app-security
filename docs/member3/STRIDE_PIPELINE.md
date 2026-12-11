# STRIDE Threat Model: CI/CD Pipeline (Member 3)

| STRIDE | Threat to the pipeline | Mitigation in this project |
|---|---|---|
| Spoofing | Attacker pushes commits pretending to be a developer | Signed commits; branch protection; 2FA on GitHub accounts |
| Tampering | Malicious edit to workflow file to skip scans | CODEOWNERS on `.github/`; required PR review; Quality Gate required |
| Tampering | Compromised third-party Action or tool (supply chain) | Pinned Semgrep version; Dependabot for Actions; minimal use of third-party Actions |
| Repudiation | Developer denies pushing vulnerable code | Signed commits, PR history, retained run logs and SARIF |
| Information disclosure | Secrets leak in code or build logs | GitHub Secrets only; `p/secrets` ruleset; `persist-credentials: false` |
| Denial of service | Build minutes exhausted, pipeline blocked | Job timeouts; concurrency cancel of old runs |
| Elevation of privilege | Workflow token used to write to repo | `permissions: contents: read` default; extra rights only per job |
| Elevation of privilege | Malicious PR from a fork reads secrets | Use `pull_request` (not `pull_request_target`); no secrets needed for scans |

Known limitations (be honest in the defense):
- SAST cannot find every flaw (logic bugs, runtime config issues). DAST and review cover the rest.
- Standard rulesets can produce false positives. Handle with documented `# nosemgrep` plus reviewer approval.
- Admins can bypass branch protection unless "include administrators" is enabled.
