from flask import Flask, render_template
import requests
import os

app = Flask(__name__)

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
REPO = "manishak-10/github-issue-tracker"

HEADERS = {
    "Authorization": f"token {GITHUB_TOKEN}"
}

@app.route("/")
def dashboard():
    issues_url = f"https://api.github.com/repos/{REPO}/issues"
    prs_url = f"https://api.github.com/repos/{REPO}/pulls"

    issues_response = requests.get(issues_url, headers=HEADERS)
    prs_response = requests.get(prs_url, headers=HEADERS)

    all_issues = issues_response.json()
    prs = prs_response.json()

    # ✅ FILTER ONLY REAL ISSUES (remove PRs)
    issues = [i for i in all_issues if "pull_request" not in i]

    issue_count = len(issues)
    pr_count = len(prs)

    return render_template(
        "index.html",
        issues=issues,
        prs=prs,
        issue_count=issue_count,
        pr_count=pr_count
    )
