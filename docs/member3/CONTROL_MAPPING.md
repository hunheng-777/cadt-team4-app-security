# Control Mapping: Member 3 (CI/CD pipeline + Semgrep SAST)

Note: verify exact control numbers against the official publications before final submission.

| Pipeline feature | NIST SP 800-53 Rev. 5 | NIST SP 800-218 (SSDF) | CIS v8.1 (per Module 4) | PCI DSS v4.0.1 | ISO/IEC 27002:2022 |
|---|---|---|---|---|---|
| Semgrep SAST on every PR | SA-11, SA-15 | PW.7 (code review / analysis) | 16 (16.2-16.5 per Module 4) | 6.2.4 | 8.28, 8.29 |
| Fail build on High/Critical | SA-11, SI-2 | PW.7, RV.1 | 16 | 6.3.1 | 8.29 |
| Injection / input validation rules | SI-10 | PW.5 | 16.1 | 6.2.4 | 8.28 |
| Secrets detection (`p/secrets`) | IA-5, SA-11 | PS.1 | 16 | 6.2.4, 8.6 | 8.4, 8.28 |
| Branch protection, required reviews, CODEOWNERS | SA-10, CM-3 | PS.1 | 16.7 (per Module 4) | 6.5.1 | 8.31, 8.32 |
| Signed commits | SA-10, AU-10 | PS.1 | 16.7 | 6.5.1 | 8.4 |
| Least-privilege workflow permissions | AC-6, CM-7 | PO.3 | 16, 5 | 7.2 | 8.2 |
| Pinned tool versions + Dependabot | SA-12, SI-2 | PS.3, PW.4 | 16.3 | 6.3.2, 6.3.3 | 8.30 |
| SARIF evidence retention (90 days) | AU-2, AU-11 | PW.7 | 8 | 10.5.1 | 8.15 |
| Unit tests + lint | SA-11 | PW.8 | 16 | 6.2.3 | 8.29 |
| Quality Gate single required check | CM-3, SA-10 | PO.3 | 16 | 6.5.1 | 8.32 |

## Control objective (one line each)

- **SA-11:** developers test and evaluate the system during development. Done by Semgrep, tests, and DAST.
- **SA-10:** developer configuration management. Done by branch protection, code owners, signed commits.
- **SI-10:** information input validation. Semgrep flags unsafe query building so only parameterized queries reach production.
- **SSDF:** secure software development framework practices (protect code, find vulnerabilities before release).
