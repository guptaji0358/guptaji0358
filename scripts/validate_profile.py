"""Validate all SVG assets, README local references, and data snapshots."""

from __future__ import annotations

import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
DATA_DIR = ROOT / "data"
README = ROOT / "README.md"


def validate_svgs() -> list[str]:
    errors: list[str] = []
    svg_files = sorted(ASSETS.rglob("*.svg"))
    if not svg_files:
        return ["No SVG files found under assets/"]
    for svg in svg_files:
        try:
            tree = ET.parse(svg)
            root = tree.getroot()
            if not root.attrib.get("viewBox"):
                errors.append(f"{svg.relative_to(ROOT)}: missing viewBox")
        except ET.ParseError as exc:
            errors.append(f"{svg.relative_to(ROOT)}: XML parse error: {exc}")
    return errors


def validate_readme_links() -> list[str]:
    errors: list[str] = []
    if not README.exists():
        return ["README.md not found"]
    text = README.read_text(encoding="utf-8")
    for match in re.finditer(r'src="([^"]+)"', text):
        src = match.group(1)
        if src.startswith("http"):
            continue
        target = ROOT / src
        if not target.exists():
            errors.append(f"README.md references missing asset: {src}")
    return errors


def validate_data() -> list[str]:
    errors: list[str] = []
    for jf in sorted(DATA_DIR.glob("*.json")):
        try:
            json.loads(jf.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"{jf.relative_to(ROOT)}: invalid JSON: {exc}")
    return errors


def main() -> int:
    errors = validate_svgs() + validate_readme_links() + validate_data()
    if errors:
        for err in errors:
            print(f"ERROR: {err}")
        return 1
    svg_count = len(list(ASSETS.rglob("*.svg")))
    print(f"OK: Validated {svg_count} SVGs, README local assets, and data snapshots.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
