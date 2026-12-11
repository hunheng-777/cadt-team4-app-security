# Interface Contract: Member 3 (CI/CD + Semgrep) <-> Team 4 members and other teams

Owner: Member 3. Status: DRAFT, to be signed by all Team 4 members in Week 1.

## 1. What the pipeline needs from teammates

| From | What | Where / format |
|---|---|---|
| Member 2 (Flask backend) | Flask app code | repo root (`app.py`, `db.py`, ...) |
| Member 2 | Python dependencies | `requirements.txt` (repo root) |
| Member 2 | Unit tests | repo root, files named `test_*.py` (pytest, mock crypto, temp DB) |
| Member 2 | App listens on port | `5000` (needed by ZAP) |
| Member 2 | SQL uses parameterized queries only | enforced by Semgrep gate |
| Member 4 (ZAP) | Implementation of job `dast-zap` | replace the TODO step in `.github/workflows/devsecops.yml` |
| Member 4 | Report artifact | artifact name `zap-report` |
| Member 5 (Syft/SBOM) | Implementation of job `sbom-syft` | replace the TODO step |
| Member 5 | SBOM artifact | artifact name `sbom-cyclonedx` (CycloneDX JSON) + signature file |
| Member 1 (architecture/API) | List of endpoints and ports for other teams | `docs/` |

## 2. What the pipeline provides

| Output | Consumer | Where |
|---|---|---|
| Semgrep SARIF report | Team 3 (Vulnerability), Team 7 (Logs), Postmortem | Security tab + artifact `semgrep-sarif` (90 days) |
| Quality Gate status check | All Team 4 members | required check named `Quality Gate` |
| Pipeline run logs | Team 7 (Audit) | GitHub Actions run logs |
| SBOM and ZAP reports | Team 3 | artifacts (from Members 5 and 4) |

## 3. Job and artifact names (do not rename without telling Member 3)

Jobs: `Lint and Unit Tests`, `Semgrep SAST`, `DAST (OWASP ZAP)`, `SBOM (Syft CycloneDX)`, `Quality Gate`
Artifacts: `semgrep-sarif`, `zap-report`, `sbom-cyclonedx`

## 4. How teammates enable their slot

Settings > Secrets and variables > Actions > Variables > New repository variable
- Member 4: `ENABLE_DAST` = `true`
- Member 5: `ENABLE_SBOM` = `true`

Once enabled, the job must pass or the Quality Gate fails.

## 5. Rules for everyone

- No direct pushes to `main`. Use a branch and a pull request.
- Branch names: `feature/<name>`, `fix/<name>`, `ci/<name>`.
- Never commit secrets. Use GitHub Secrets.
- Pipeline severity policy: Semgrep ERROR (High/Critical) fails the build.
- Any change to `.github/` needs Member 3 review (CODEOWNERS).

## 6. Signatures

| Member | Name | GitHub username | Date |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |

## 7. Notes for Member 4 (ZAP) from Member 2's README

- Health endpoint: `GET /healthz` (no auth). App on `http://127.0.0.1:5000`.
- Offline scan instance env vars: `USE_MOCK_CRYPTO=true`, `AUTH_MODE=hs256`, `DATABASE_PATH=data/scan.db`, then `python -c "import db; db.init_db(); db.seed()"` and `python app.py`.
- Authenticated scans need `JWT_SECRET` (store as a GitHub Secret, never in code) and a Bearer token; see Member 2's README.
