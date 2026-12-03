"""Generate cohesive dark-theme SVG project cards and activity summary."""

from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
CARDS_DIR = ASSETS / "project-cards"
ACTIVITY_DIR = ASSETS / "activity"
DATA_DIR = ROOT / "data"

PROJECTS = [
    {
        "slug": "motiva",
        "name": "Motiva",
        "category": "DESKTOP ENGINE",
        "accent": "#58A6FF",
        "lang": "C++ · Qt 6 · Win32",
        "summary": "Native Windows live-wallpaper engine (v2.0.0) rendering video, GIF, and slideshows behind desktop icons via DirectComposition.",
    },
    {
        "slug": "dockly",
        "name": "Dockly",
        "category": "DESKTOP LAUNCHER",
        "accent": "#3FB950",
        "lang": "C++17 · QML · GLSL",
        "summary": "GPU-rendered Windows launcher and shortcut hub with honeycomb, orbit, and grid layouts, radial ring, and workspace connectors.",
    },
    {
        "slug": "code-lens",
        "name": "Code-Lens",
        "category": "DEVELOPER TOOL",
        "accent": "#D2A8FF",
        "lang": "Python · PySide6",
        "summary": "Precision line and symbol search combining a self-contained CLI tool and a glassy PySide6 desktop app with live disk reload.",
    },
    {
        "slug": "pixelbridge",
        "name": "Pixelbridge",
        "category": "UTILITY & CLI",
        "accent": "#79C0FF",
        "lang": "C++ · Qt · CLI",
        "summary": "Offline Windows desktop application and CLI (qrs_cli.exe) for scanning, batch-processing, and generating QR codes.",
    },
    {
        "slug": "resora",
        "name": "RESORA",
        "category": "IMAGE ANALYZER",
        "accent": "#F2CC60",
        "lang": "C++ · Python · GUI",
        "summary": "Read-only Windows image resolution analyzer inspecting headers without decoding pixels, with EXIF classification and CSV/TXT export.",
    },
    {
        "slug": "voicely",
        "name": "Voicely",
        "category": "OFFLINE-FIRST AI",
        "accent": "#FF7B72",
        "lang": "Python · Kokoro-82M · ONNX",
        "summary": "Offline-first speech engine supporting local Kokoro-82M synthesis and opt-in Gemini speech generation with voice profiles.",
    },
]


def wrap_text(text: str, max_chars: int = 56) -> list[str]:
    """Wrap text into at most 2 concise lines."""
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        candidate = f"{current} {word}".strip()
        if len(candidate) <= max_chars:
            current = candidate
        else:
            lines.append(current)
            current = word
            if len(lines) == 2:
                break
    if current and len(lines) < 2:
        lines.append(current)
    return lines[:2]


def render_project_card(proj: dict) -> str:
    """Render a 580x156 dark-theme SVG project card."""
    name = html.escape(proj["name"])
    cat = html.escape(proj["category"])
    lang = html.escape(proj["lang"])
    accent = proj["accent"]
    lines = [html.escape(line) for line in wrap_text(proj["summary"], 58)]
    line1 = lines[0] if len(lines) > 0 else ""
    line2 = lines[1] if len(lines) > 1 else ""

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="580" height="156" viewBox="0 0 580 156" role="img" aria-label="{name} — {cat}">
  <defs>
    <linearGradient id="bg-{proj["slug"]}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0D1117"/>
      <stop offset="100%" stop-color="#131922"/>
    </linearGradient>
  </defs>
  <rect x="0.5" y="0.5" width="579" height="155" rx="12" fill="url(#bg-{proj["slug"]})" stroke="#242E42"/>
  <rect x="0.5" y="18" width="3" height="28" rx="1.5" fill="{accent}"/>
  <text x="24" y="34" fill="{accent}" font-family="Segoe UI, Inter, Arial, sans-serif" font-size="11" font-weight="600" letter-spacing="1.2">{cat}</text>
  <text x="24" y="60" fill="#F0F6FC" font-family="Segoe UI, Inter, Arial, sans-serif" font-size="20" font-weight="700">{name}</text>
  <text x="24" y="88" fill="#9CA3AF" font-family="Segoe UI, Inter, Arial, sans-serif" font-size="13">{line1}</text>
  <text x="24" y="108" fill="#9CA3AF" font-family="Segoe UI, Inter, Arial, sans-serif" font-size="13">{line2}</text>
  <line x1="24" y1="124" x2="556" y2="124" stroke="#1F2937" stroke-width="1"/>
  <circle cx="30" cy="140" r="4" fill="{accent}"/>
  <text x="42" y="144" fill="#C9D1D9" font-family="Consolas, monospace" font-size="12">{lang}</text>
  <text x="556" y="144" text-anchor="end" fill="#6E7681" font-family="Segoe UI, Inter, Arial, sans-serif" font-size="11">github.com/guptaji0358/{name}</text>
</svg>
'''


def render_activity_summary() -> str:
    """Render a 1200x132 verified activity summary SVG."""
    repos_count = 46
    prs_count = 29
    repos_file = DATA_DIR / "repos.json"
    prs_file = DATA_DIR / "prs_issues.json"
    if repos_file.exists():
        repos_count = len(json.loads(repos_file.read_text(encoding="utf-8")))
    if prs_file.exists():
        prs_count = json.loads(prs_file.read_text(encoding="utf-8")).get("total_count", 29)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="132" viewBox="0 0 1200 132" role="img" aria-label="Verified GitHub Activity Summary">
  <rect x="0.5" y="0.5" width="1199" height="131" rx="12" fill="#0D1117" stroke="#242E42"/>
  <text x="32" y="34" fill="#58A6FF" font-family="Segoe UI, Inter, Arial, sans-serif" font-size="11" font-weight="600" letter-spacing="1.4">VERIFIED GITHUB SNAPSHOT · @GUPTAJI0358</text>
  <line x1="32" y1="48" x2="1168" y2="48" stroke="#1F2937" stroke-width="1"/>

  <text x="32" y="84" fill="#F0F6FC" font-family="Segoe UI, Inter, Arial, sans-serif" font-size="26" font-weight="700">{repos_count}</text>
  <text x="32" y="106" fill="#9CA3AF" font-family="Segoe UI, Inter, Arial, sans-serif" font-size="12">Public Repositories</text>

  <line x1="310" y1="62" x2="310" y2="112" stroke="#1F2937" stroke-width="1"/>
  <text x="342" y="84" fill="#3FB950" font-family="Segoe UI, Inter, Arial, sans-serif" font-size="26" font-weight="700">{prs_count}</text>
  <text x="342" y="106" fill="#9CA3AF" font-family="Segoe UI, Inter, Arial, sans-serif" font-size="12">Public Pull Requests</text>

  <line x1="620" y1="62" x2="620" y2="112" stroke="#1F2937" stroke-width="1"/>
  <text x="652" y="84" fill="#D2A8FF" font-family="Segoe UI, Inter, Arial, sans-serif" font-size="22" font-weight="700">C++ · Python</text>
  <text x="652" y="106" fill="#9CA3AF" font-family="Segoe UI, Inter, Arial, sans-serif" font-size="12">Primary Languages</text>

  <line x1="920" y1="62" x2="920" y2="112" stroke="#1F2937" stroke-width="1"/>
  <text x="952" y="84" fill="#F2CC60" font-family="Segoe UI, Inter, Arial, sans-serif" font-size="22" font-weight="700">Qt 6 · Win32 · AI</text>
  <text x="952" y="106" fill="#9CA3AF" font-family="Segoe UI, Inter, Arial, sans-serif" font-size="12">Core Focus Areas</text>
</svg>
'''


def main() -> int:
    CARDS_DIR.mkdir(parents=True, exist_ok=True)
    ACTIVITY_DIR.mkdir(parents=True, exist_ok=True)

    for proj in PROJECTS:
        out = CARDS_DIR / f"{proj['slug']}.svg"
        out.write_text(render_project_card(proj), encoding="utf-8")

    (ACTIVITY_DIR / "activity-summary.svg").write_text(render_activity_summary(), encoding="utf-8")
    print(f"Generated {len(PROJECTS)} project cards and activity-summary.svg")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
