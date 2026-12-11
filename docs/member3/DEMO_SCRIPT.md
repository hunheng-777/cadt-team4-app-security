# Live Demo Script (Member 3), about 3 minutes

Goal: show the pipeline blocking a SQL injection commit, then passing after the fix.

## Prepare (before the demo)
Have `app/app.py` from Member 2 on `main`, pipeline green.

## Step 1: push vulnerable code
```bash
git checkout -b demo/sqli
```
Add to `app/vulnerable_demo.py`:
```python
import sqlite3
from flask import request

def get_user():
    username = request.args.get("username", "")
    conn = sqlite3.connect("app.db")
    cursor = conn.cursor()
    cursor.execute("SELECT id, email, role FROM users WHERE username = '" + username + "'")
    return cursor.fetchone()
```
```bash
git add app/vulnerable_demo.py
git commit -S -m "demo: vulnerable query"
git push -u origin demo/sqli
```
Open a pull request. Show: **Semgrep SAST fails (red)**, **Quality Gate fails**, merge is blocked, finding visible in the Security tab / SARIF artifact.

## Step 2: fix it
Replace the query with:
```python
cursor.execute(
    "SELECT id, email, role FROM users WHERE username = ?", (username,)
)
```
```bash
git commit -S -am "fix: parameterized query"
git push
```
Show: pipeline green, merge allowed after code owner approval.

## Step 3: clean up
Close the PR and delete the branch `demo/sqli`.

## Board questions to rehearse (Part C)
1. **Can SAST be bypassed?** Yes, by logic flaws or code Semgrep has no rule for, or by editing the workflow. Mitigations: DAST, code review, CODEOWNERS on `.github/`, required Quality Gate.
2. **False positives?** Triage per finding; suppress with `# nosemgrep: <rule-id>` plus a reason and reviewer approval.
3. **What if the pipeline itself is compromised?** Least-privilege token, pinned tools, Dependabot, no `pull_request_target`, protected workflow files.
4. **Why only ERROR severity blocks?** Balance: block High/Critical, still report everything in SARIF.
5. **Why Semgrep and not only DAST?** SAST finds flaws early, in code, before the app runs.
6. **How do you prove evidence?** Run logs, SARIF artifact kept 90 days, signed commits, PR history.
