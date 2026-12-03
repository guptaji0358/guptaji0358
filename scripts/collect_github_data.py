"""Collect verified public GitHub data for guptaji0358 into data/."""

from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
USERNAME = "guptaji0358"


def gh_api(endpoint: str) -> object:
    """Call `gh api` and parse JSON output."""
    out = subprocess.check_output(["gh", "api", endpoint], text=True, encoding="utf-8")
    return json.loads(out)


def collect() -> dict:
    """Fetch public repos, PRs/issues, and recent events."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    user = gh_api(f"users/{USERNAME}")
    repos_raw = gh_api(f"users/{USERNAME}/repos?per_page=100&type=owner&sort=updated")
    repos = [
        {
            "name": r["name"],
            "description": r["description"],
            "language": r["language"],
            "stars": r["stargazers_count"],
            "forks": r["forks_count"],
            "topics": r.get("topics", []),
            "pushed_at": r["pushed_at"],
            "homepage": r["homepage"],
            "fork": r["fork"],
            "url": r["html_url"],
        }
        for r in repos_raw
        if not r.get("private")
    ]

    prs_issues = gh_api(f"search/issues?q=author:{USERNAME}+is:public&per_page=50")
    events = gh_api(f"users/{USERNAME}/events/public?per_page=30")

    (DATA_DIR / "user.json").write_text(json.dumps(user, indent=2), encoding="utf-8")
    (DATA_DIR / "repos.json").write_text(json.dumps(repos, indent=2), encoding="utf-8")
    (DATA_DIR / "prs_issues.json").write_text(json.dumps(prs_issues, indent=2), encoding="utf-8")
    (DATA_DIR / "events.json").write_text(json.dumps(events, indent=2), encoding="utf-8")

    return {"repos": len(repos), "prs_issues": prs_issues.get("total_count", 0), "events": len(events)}


def summarize() -> None:
    """Print a concise summary of collected data."""
    repos = json.loads((DATA_DIR / "repos.json").read_text(encoding="utf-8"))
    prs_raw = json.loads((DATA_DIR / "prs_issues.json").read_text(encoding="utf-8"))["items"]
    targets = {"Code-Lens", "Dockly", "Motiva", "RobinLab", "Voicely", "TaskNest", "RESORA", "Pixelbridge"}

    print("=== Target Repositories ===")
    for r in repos:
        if r["name"] in targets:
            print(f"- {r['name']} | {r['language']} | stars={r['stars']} | pushed={r['pushed_at'][:10]} | {r['description']}")

    prs = [i for i in prs_raw if "pull_request" in i]
    issues = [i for i in prs_raw if "pull_request" not in i]
    print(f"\n=== Public PRs ({len(prs)}) & Issues ({len(issues)}) ===")
    for p in prs[:10]:
        repo = p["repository_url"].split("repos/")[-1]
        print(f"- PR [{p['state']}] {repo}: {p['title']}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Collect and summarize public GitHub data.")
    parser.add_argument("--fetch", action="store_true", help="Fetch fresh data from GitHub API via gh.")
    args = parser.parse_args()
    if args.fetch:
        stats = collect()
        print(f"Fetched: {stats}")
    summarize()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
