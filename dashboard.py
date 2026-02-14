from flask import Flask, render_template, request
import requests
import os

app = Flask(__name__)

# GitHub details
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
OWNER = "manishak-10"
REPO = "github-issue-tracker"

HEADERS = {
    "Authorization": f"token {GITHUB_TOKEN}"
}

@app.route("/")
def dashboard():
    issues_url = f"https://api.github.com/repos/{OWNER}/{REPO}/issues"
    prs_url = f"https://api.github.com/repos/{OWNER}/{REPO}/pulls"

    issues_response = requests.get(issues_url, headers=HEADERS)
    prs_response = requests.get(prs_url, headers=HEADERS)

    if issues_response.status_code != 200 or prs_response.status_code != 200:
        return "GitHub API error. Check token or repo.", 500

    all_issues = issues_response.json()
    prs = prs_response.json()

    issues = [i for i in all_issues if "pull_request" not in i]

    return render_template(
        "index.html",
        issues=issues,
        prs=prs,
        issue_count=len(issues),
        pr_count=len(prs)
    )

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json
    print("Webhook received:", data)
    return "OK", 200
