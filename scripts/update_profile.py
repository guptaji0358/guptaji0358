#!/usr/bin/env python3
"""Profile validation and metadata helper for guptaji0358/guptaji0358.

Uses only the Python standard library so it runs cleanly in CI and locally
without external dependencies.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README_PATH = ROOT / "README.md"
ASSETS_DIR = ROOT / "assets"
GITHUB_USER = "guptaji0358"


def validate_svgs(assets_dir: Path) -> list[str]:
    """Validate that all SVG files in assets_dir are well-formed XML with dimensions."""
    errors: list[str] = []
    svg_files = sorted(assets_dir.glob("*.svg"))
    if not svg_files:
        return ["No SVG files found in assets/"]

    for svg_path in svg_files:
        try:
            tree = ET.parse(svg_path)
            root = tree.getroot()
        except ET.ParseError as exc:
            errors.append(f"{svg_path.name}: XML parse error: {exc}")
            continue

        tag = root.tag.split("}")[-1]
        if tag != "svg":
            errors.append(f"{svg_path.name}: Root element is <{tag}>, expected <svg>")
            continue

        for attr in ("viewBox", "width", "height"):
            if attr not in root.attrib:
                errors.append(f"{svg_path.name}: Missing required attribute '{attr}'")

    return errors


def validate_readme_assets(readme_path: Path, root_dir: Path) -> list[str]:
    """Verify that local image paths referenced in README.md exist on disk."""
    if not readme_path.exists():
        return ["README.md not found"]

    content = readme_path.read_text(encoding="utf-8")
    errors: list[str] = []

    # Match <img src="..."> and Markdown ![alt](path)
    html_imgs = re.findall(r'<img[^>]+src=["\']([^"\']+)["\']', content)
    md_imgs = re.findall(r'!\[[^\]]*\]\(([^)]+)\)', content)

    for ref in html_imgs + md_imgs:
        if ref.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target = (root_dir / ref).resolve()
        if not target.exists():
            errors.append(f"Missing local asset referenced in README.md: {ref}")

    return errors


def fetch_public_repos(username: str) -> list[dict]:
    """Fetch public repositories for username from the GitHub REST API."""
    url = f"https://api.github.com/users/{username}/repos?per_page=100&sort=pushed"
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": f"{username}-profile-script",
        },
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate and inspect GitHub profile assets.")
    parser.add_argument("--check", action="store_true", help="Run SVG and README asset checks.")
    parser.add_argument("--fetch", action="store_true", help="Fetch public repo summary from GitHub API.")
    args = parser.parse_args()

    if not args.check and not args.fetch:
        args.check = True

    exit_code = 0

    if args.check:
        svg_errors = validate_svgs(ASSETS_DIR)
        readme_errors = validate_readme_assets(README_PATH, ROOT)
        all_errors = svg_errors + readme_errors
        if all_errors:
            for err in all_errors:
                print(f"ERROR: {err}", file=sys.stderr)
            exit_code = 1
        else:
            print("OK: All SVGs and README local asset references are valid.")

    if args.fetch:
        try:
            repos = fetch_public_repos(GITHUB_USER)
            print(f"Fetched {len(repos)} public repositories for @{GITHUB_USER}.")
            for repo in repos[:10]:
                lang = repo.get("language") or "Unknown"
                print(f"  - {repo['name']} ({lang}) — pushed {repo['pushed_at']}")
        except (urllib.error.URLError, TimeoutError) as exc:
            print(f"WARNING: Could not fetch GitHub API data: {exc}", file=sys.stderr)
            exit_code = 1

    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
