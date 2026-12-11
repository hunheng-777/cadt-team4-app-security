# Setup Guide (Member 3): do these once on the team repo

Repo: https://github.com/hunheng-777/cadt-team4-app-security

## 1. Add the files
Copy this package's contents into the repo root (keep your existing README.md), then:

```bash
git add .
git commit -m "ci: add DevSecOps pipeline, Semgrep SAST, docs"
git push origin main
```
(Do this first push before branch protection is on.)

## 2. Invite teammates
Settings > Collaborators > Add people (Members 1, 2, 4, 5). Add their usernames to `.github/CODEOWNERS`.

## 3. Enable Code Scanning (for SARIF in the Security tab)
Public repo: it is free, go to Security > Code scanning. Private repo needs GitHub Advanced Security. If unavailable, the upload step is skipped safely and SARIF is still kept as the `semgrep-sarif` artifact.

## 4. Check workflow permissions
Settings > Actions > General > Workflow permissions: choose **Read repository contents permission**.

## 5. Branch protection (Settings > Branches > Add branch protection rule, pattern `main`)
- Require a pull request before merging
- Require approvals: 1
- Require review from Code Owners
- Require status checks to pass: select **Quality Gate** (run the pipeline once first so it appears)
- Require branches to be up to date
- Require signed commits
- Do not allow bypassing the above settings (include administrators)
- Block force pushes

## 6. Signed commits (each member, once)
Easiest on Windows: use SSH signing.
```bash
ssh-keygen -t ed25519 -C "your-email"
git config --global gpg.format ssh
git config --global user.signingkey ~/.ssh/id_ed25519.pub
git config --global commit.gpgsign true
```
Then GitHub > Settings > SSH and GPG keys > New SSH key > Key type: **Signing Key**, paste the `.pub` content.

## 7. Secrets and variables
- Secrets (if needed later): Settings > Secrets and variables > Actions > Secrets
- Variables for slots: `ENABLE_DAST`, `ENABLE_SBOM` (set to `true` when Members 4 and 5 are ready)

## 8. Verify
Run the demo in DEMO_SCRIPT.md. Bad code must fail, fixed code must pass.
