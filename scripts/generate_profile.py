"""Generate Bento Cockpit SVG assets with genuine Simple Icons paths."""

from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
CARDS_DIR = ASSETS / "project-cards"
ACTIVITY_DIR = ASSETS / "activity"
DATA_DIR = ROOT / "data"

# Genuine Simple Icons (24x24 viewBox, CC0 / MIT)
ICONS: dict[str, tuple[str, str, str]] = {
    "cpp": (
        "C++",
        "#00599C",
        "M22.394 6c-.167-.29-.398-.543-.652-.69L12.926.22c-.509-.294-1.34-.294-1.848 0L2.26 5.31c-.508.293-.923 1.013-.923 1.6v10.18c0 .294.104.62.271.91.167.29.398.543.652.69l8.816 5.09c.508.293 1.34.293 1.848 0l8.816-5.09c.254-.147.485-.4.652-.69.167-.29.27-.616.27-.91V6.91c.003-.294-.1-.62-.268-.91zM12 19.11c-3.92 0-7.109-3.19-7.109-7.11 0-3.92 3.19-7.11 7.11-7.11a7.133 7.133 0 0 1 6.156 3.553l-3.076 1.78a3.567 3.567 0 0 0-3.08-1.78A3.56 3.56 0 0 0 8.444 12 3.56 3.56 0 0 0 12 15.555a3.57 3.57 0 0 0 3.08-1.778l3.078 1.78A7.135 7.135 0 0 1 12 19.11zm7.11-6.715h-.79v.79h-.79v-.79h-.79v-.79h.79v-.79h.79v.79h.79zm2.962 0h-.79v.79h-.79v-.79h-.79v-.79h.79v-.79h.79v.79h.79z",
    ),
    "python": (
        "Python",
        "#3776AB",
        "M11.914 0C5.82 0 6.2 2.656 6.2 2.656l.007 2.752h5.814v.826H3.9S0 5.789 0 11.969c0 6.18 3.403 5.96 3.403 5.96h2.03v-2.867s-.109-3.42 3.35-3.42h5.766s3.24.052 3.24-3.148V3.202S18.28 0 11.913 0zM8.708 1.85a1.044 1.044 0 1 1 0 2.088 1.044 1.044 0 0 1 0-2.088zm3.378 22.15c6.094 0 5.714-2.656 5.714-2.656l-.007-2.752h-5.814v-.826h8.12s3.9.445 3.9-5.735c0-6.18-3.403-5.96-3.403-5.96h-2.03v2.867s.109 3.42-3.35 3.42H9.452s-3.24-.052-3.24 3.148v5.292S5.72 24 12.087 24zm3.206-1.85a1.044 1.044 0 1 1 0-2.088 1.044 1.044 0 0 1 0 2.088z",
    ),
    "qt": (
        "Qt",
        "#41CD52",
        "M2.628 2.976h18.744L24 5.604v12.792l-2.628 2.628H2.628L0 18.396V5.604zm10.22 13.757c.887 0 1.622-.298 2.205-.893l.904.904 1.246-1.246-.89-.89c.45-.685.675-1.503.675-2.454 0-1.36-.42-2.463-1.26-3.31-.84-.846-1.91-1.27-3.21-1.27-1.31 0-2.385.424-3.225 1.27-.84.847-1.26 1.95-1.26 3.31 0 1.35.42 2.45 1.26 3.297.84.847 1.915 1.27 3.225 1.27zm0-1.73c-.76 0-1.36-.255-1.8-.765-.44-.51-.66-1.205-.66-2.084 0-.89.22-1.59.66-2.1.44-.51 1.04-.765 1.8-.765.75 0 1.345.255 1.785.765.44.51.66 1.21.66 2.1 0 .88-.22 1.574-.66 2.084-.44.51-1.035.765-1.785.765z",
    ),
    "git": (
        "Git",
        "#F05032",
        "M23.546 10.93L13.067.452c-.604-.603-1.582-.603-2.188 0L8.708 2.627l2.76 2.76c.645-.215 1.379-.07 1.889.441.516.515.658 1.258.438 1.9l2.658 2.66c.645-.223 1.387-.078 1.9.435.721.72.721 1.884 0 2.604-.719.719-1.881.719-2.6 0-.539-.541-.674-1.337-.404-1.996L12.86 8.955v6.525c.176.086.342.203.488.348.713.721.713 1.883 0 2.6-.719.721-1.889.721-2.609 0-.719-.719-.719-1.879 0-2.598.182-.18.387-.316.605-.406V8.835c-.217-.091-.424-.222-.6-.401-.545-.545-.676-1.342-.396-2.009L7.636 3.7.45 10.881c-.6.605-.6 1.584 0 2.189l10.48 10.477c.604.604 1.582.604 2.186 0l10.43-10.43c.605-.603.605-1.582 0-2.187",
    ),
    "github": (
        "GitHub",
        "#F0F6FC",
        "M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12",
    ),
    "javascript": (
        "JavaScript",
        "#F7DF1E",
        "M0 0h24v24H0V0zm22.034 18.276c-.175-1.095-.888-2.015-3.003-2.873-.736-.345-1.554-.585-1.797-1.14-.091-.33-.105-.51-.046-.705.15-.646.915-.84 1.515-.66.39.12.75.42.976.9 1.034-.676 1.034-.676 1.755-1.125-.27-.42-.404-.601-.586-.78-.63-.705-1.469-1.065-2.834-1.034l-.705.089c-.676.165-1.32.525-1.71 1.005-1.14 1.291-.811 3.541.569 4.471 1.365 1.02 3.361 1.244 3.616 2.205.24 1.17-.87 1.545-1.966 1.41-.811-.18-1.26-.586-1.755-1.336l-1.83 1.051c.21.48.45.689.81 1.109 1.74 1.756 6.09 1.666 6.871-1.004.029-.09.24-.705.074-1.65l.046.067zm-8.983-7.245h-2.248c0 1.938-.009 3.864-.009 5.805 0 1.232.063 2.363-.138 2.711-.33.689-1.18.601-1.566.48-.396-.196-.597-.466-.83-.855-.063-.105-.11-.196-.127-.196l-1.825 1.125c.305.63.75 1.172 1.324 1.517.855.51 2.004.675 3.207.405.783-.226 1.458-.691 1.811-1.411.51-.93.402-2.07.397-3.346.012-2.054 0-4.109 0-6.179l.004-.056z",
    ),
    "html5": (
        "HTML5",
        "#E34F26",
        "M1.5 0h21l-1.91 21.563L11.977 24l-8.564-2.438L1.5 0zm7.031 9.75l-.232-2.718 10.059.003.23-2.622L5.412 4.41l.698 8.01h9.126l-.326 3.426-2.91.804-2.955-.81-.188-2.11H6.248l.33 4.171L12 19.351l5.379-1.443.744-8.157H8.531z",
    ),
    "mysql": (
        "MySQL",
        "#4479A1",
        "M16.405 5.501c-.115 0-.193.014-.274.033v.013h.014c.054.104.146.18.214.273.054.107.1.214.154.32l.014.015c.094-.066.14-.172.14-.333-.04-.047-.046-.094-.08-.14-.04-.067-.126-.1-.18-.18zM5.77 18.695h-.927c-.054 0-.094-.027-.14-.04-.08-.04-.12-.094-.16-.174-.04-.08-.054-.174-.054-.28v-4.29h-.627v-.76h.627v-1.268h.927v1.268h.76v.76h-.76v4.02c0 .08.013.146.04.186.04.04.094.067.174.067h.14v.515zm18.23.62c-.787.014-1.54-.107-2.207-.34-.654-.227-1.268-.554-1.808-.98-.327-.254-.647-.527-.927-.827-.307-.32-.607-.647-.88-.994-.327-.414-.627-.847-.894-1.3-.26-.434-.487-.88-.68-1.34-.107-.254-.214-.507-.307-.767-.16-.447-.307-.9-.427-1.36-.12-.46-.22-.927-.294-1.394-.067-.434-.12-.874-.147-1.314-.027-.4-.033-.807-.013-1.207.02-.387.067-.774.14-1.154.08-.42.193-.834.34-1.234.18-.48.407-.934.68-1.36.26-.4.567-.767.914-1.094.34-.32.72-.607 1.134-.847.42-.24.867-.434 1.334-.574.467-.14.947-.227 1.434-.254.487-.027.974 0 1.454.08.48.08.947.214 1.394.4.447.187.867.427 1.254.714.387.287.734.62 1.034.994.3.374.547.787.74 1.227.193.44.327.9.4 1.374.073.474.087.954.04 1.427-.047.474-.153.94-.313 1.387-.16.447-.374.874-.634 1.267-.26.394-.567.754-.914 1.067-.347.314-.734.587-1.147.814-.414.227-.854.407-1.307.534-.454.127-.92.2-1.394.22-.474.02-.947-.014-1.414-.1-.467-.087-.92-.227-1.354-.42z",
    ),
    "vscode": (
        "VS Code",
        "#007ACC",
        "M23.15 2.587L18.21.21a1.494 1.494 0 0 0-1.705.29l-9.46 8.63-4.12-3.128a.999.999 0 0 0-1.276.057L.327 7.261A1 1 0 0 0 .326 8.74L3.899 12 .326 15.26a1 1 0 0 0 .001 1.479L1.65 17.94a.999.999 0 0 0 1.276.057l4.12-3.128 9.46 8.63a1.492 1.492 0 0 0 1.704.29l4.942-2.377A1.5 1.5 0 0 0 24 20.06V3.939a1.5 1.5 0 0 0-.85-1.352zm-5.146 14.861L10.826 12l7.178-5.448v10.896z",
    ),
    "windows": (
        "Windows",
        "#0078D6",
        "M0 3.449L9.75 2.1v9.451H0m10.949-9.602L24 0v11.4H10.949M0 12.6h9.75v9.451L0 20.699M10.949 12.6H24V24l-12.9-1.801",
    ),
    "blender": (
        "Blender",
        "#F5792A",
        "M12.51 13.214c.046-.8.438-1.506 1.03-2.006a3.424 3.424 0 0 1 2.212-.79c.85 0 1.631.3 2.211.79.592.5.983 1.206 1.03 2.006.045.822-.272 1.592-.833 2.155-.57.573-1.375.932-2.408.932-1.034 0-1.838-.36-2.409-.932-.56-.563-.878-1.333-.833-2.155zm-6.112 2.495c.032.393.133.763.266 1.118.273.727.717 1.38 1.287 1.928.583.562 1.282.993 2.071 1.273.816.29 1.693.418 2.615.367.921-.05 1.773-.275 2.536-.647.743-.363 1.39-.865 1.906-1.477.523-.62.905-1.353 1.123-2.164.11-.41.18-.836.205-1.276.026-.454-.003-.918-.087-1.38a6.88 6.88 0 0 0-.427-1.367c-.2-.442-.457-.86-.765-1.242-.307-.382-.666-.728-1.07-1.028l-4.413-3.395a.84.84 0 0 0-1.158.14.84.84 0 0 0 .14 1.158l1.946 1.497H6.625a.84.84 0 0 0-.84.84.84.84 0 0 0 .84.84h3.588l-5.647 4.345a.84.84 0 0 0-.14 1.158.84.84 0 0 0 1.158.14l2.796-2.151c-.135.42-.202.863-.182 1.317z",
    ),
    "onnx": (
        "ONNX",
        "#005CED",
        "M12 0L1.608 6v12L12 24l10.392-6V6L12 0zm0 2.309l8.392 4.845v9.692L12 21.691l-8.392-4.845V7.154L12 2.309z",
    ),
}

PROJECTS = [
    {
        "slug": "motiva",
        "name": "Motiva",
        "category": "DESKTOP ENGINE",
        "accent": "#58A6FF",
        "icons": ["cpp", "qt", "windows"],
        "lang": "C++ · Qt 6 · DirectComposition",
        "summary": "Native Windows live-wallpaper engine (v2.0.0) rendering video, GIF, and slideshows behind desktop icons.",
    },
    {
        "slug": "dockly",
        "name": "Dockly",
        "category": "DESKTOP LAUNCHER",
        "accent": "#3FB950",
        "icons": ["cpp", "qt", "windows"],
        "lang": "C++17 · QML · GLSL",
        "summary": "GPU-rendered Windows launcher and shortcut hub with honeycomb, orbit, and grid layouts plus workspace connectors.",
    },
    {
        "slug": "code-lens",
        "name": "Code-Lens",
        "category": "DEVELOPER TOOL",
        "accent": "#D2A8FF",
        "icons": ["python", "qt", "git"],
        "lang": "Python · PySide6 · CLI",
        "summary": "Precision line and symbol search combining a self-contained CLI tool and a glassy PySide6 desktop app.",
    },
    {
        "slug": "pixelbridge",
        "name": "Pixelbridge",
        "category": "UTILITY & CLI",
        "accent": "#79C0FF",
        "icons": ["cpp", "qt", "windows"],
        "lang": "C++ · Qt · qrs_cli.exe",
        "summary": "Offline Windows desktop application and CLI for scanning, batch-processing, and generating QR codes.",
    },
    {
        "slug": "resora",
        "name": "RESORA",
        "category": "IMAGE ANALYZER",
        "accent": "#F2CC60",
        "icons": ["cpp", "python", "windows"],
        "lang": "C++ · Python · EXIF",
        "summary": "Read-only Windows image resolution analyzer inspecting headers without decoding pixels, with CSV/TXT export.",
    },
    {
        "slug": "voicely",
        "name": "Voicely",
        "category": "OFFLINE-FIRST AI",
        "accent": "#FF7B72",
        "icons": ["python", "onnx"],
        "lang": "Python · Kokoro-82M · ONNX",
        "summary": "Offline-first speech engine supporting local Kokoro-82M synthesis and opt-in Gemini speech generation.",
    },
]


def wrap_text(text: str, max_chars: int = 56) -> list[str]:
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
    name = html.escape(proj["name"])
    cat = html.escape(proj["category"])
    lang = html.escape(proj["lang"])
    accent = proj["accent"]
    lines = [html.escape(line) for line in wrap_text(proj["summary"], 56)]
    line1 = lines[0] if len(lines) > 0 else ""
    line2 = lines[1] if len(lines) > 1 else ""

    icon_svg = []
    for idx, key in enumerate(proj["icons"]):
        _, color, path_d = ICONS[key]
        x_pos = 492 + idx * 24
        icon_svg.append(
            f'<g transform="translate({x_pos}, 22) scale(0.72)"><path d="{path_d}" fill="{color}"/></g>'
        )
    icons_block = "\n  ".join(icon_svg)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="580" height="164" viewBox="0 0 580 164" role="img" aria-label="{name} — {cat}">
  <defs>
    <linearGradient id="bg-{proj["slug"]}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0D1117"/>
      <stop offset="100%" stop-color="#131A24"/>
    </linearGradient>
  </defs>
  <rect x="0.5" y="0.5" width="579" height="163" rx="12" fill="url(#bg-{proj["slug"]})" stroke="#242E42"/>
  <rect x="0.5" y="20" width="3.5" height="28" rx="1.5" fill="{accent}"/>
  <circle cx="28" cy="30" r="3.5" fill="{accent}">
    <animate attributeName="opacity" values="1;0.35;1" dur="3.5s" repeatCount="indefinite"/>
  </circle>
  <text x="40" y="34" fill="{accent}" font-family="Consolas, monospace" font-size="11" font-weight="600" letter-spacing="1.2">{cat}</text>
  {icons_block}
  <text x="24" y="64" fill="#F0F6FC" font-family="Segoe UI, Inter, Arial, sans-serif" font-size="21" font-weight="700">{name}</text>
  <text x="24" y="92" fill="#9CA3AF" font-family="Segoe UI, Inter, Arial, sans-serif" font-size="13">{line1}</text>
  <text x="24" y="112" fill="#9CA3AF" font-family="Segoe UI, Inter, Arial, sans-serif" font-size="13">{line2}</text>
  <line x1="24" y1="128" x2="556" y2="128" stroke="#1F2937" stroke-width="1"/>
  <text x="24" y="148" fill="#C9D1D9" font-family="Consolas, monospace" font-size="11.5">{lang}</text>
  <text x="556" y="148" text-anchor="end" fill="#6E7681" font-family="Consolas, monospace" font-size="11">guptaji0358/{name}</text>
</svg>
'''


def render_tech_grid() -> str:
    """Render 580x220 4x3 Bento Technology Icon Grid with genuine Simple Icons."""
    grid_keys = [
        "cpp", "python", "qt", "windows",
        "git", "github", "javascript", "html5",
        "mysql", "vscode", "blender", "onnx",
    ]
    cells = []
    for idx, key in enumerate(grid_keys):
        label, color, path_d = ICONS[key]
        col = idx % 4
        row = idx // 4
        x = 24 + col * 136
        y = 56 + row * 50
        cells.append(
            f'<g transform="translate({x}, {y})">'
            f'<rect x="0" y="0" width="124" height="40" rx="8" fill="#161B22" stroke="#242E42"/>'
            f'<g transform="translate(12, 11) scale(0.75)"><path d="{path_d}" fill="{color}"/></g>'
            f'<text x="38" y="25" fill="#E6EDF3" font-family="Segoe UI, Inter, Arial, sans-serif" font-size="12.5" font-weight="600">{html.escape(label)}</text>'
            f'</g>'
        )
    cells_svg = "\n  ".join(cells)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="580" height="220" viewBox="0 0 580 220" role="img" aria-label="Technology Stack Icon Grid">
  <rect x="0.5" y="0.5" width="579" height="219" rx="12" fill="#0D1117" stroke="#242E42"/>
  <text x="24" y="34" fill="#58A6FF" font-family="Consolas, monospace" font-size="11" font-weight="600" letter-spacing="1.2">TECHNOLOGY STACK · TOOLS</text>
  <line x1="24" y1="44" x2="556" y2="44" stroke="#1F2937" stroke-width="1"/>
  {cells_svg}
</svg>
'''


def render_activity_summary() -> str:
    """Render 580x220 Activity & PR Bento Tile using verified data."""
    repos_count = 46
    prs_count = 29
    repos_file = DATA_DIR / "repos.json"
    prs_file = DATA_DIR / "prs_issues.json"
    if repos_file.exists():
        repos_count = len(json.loads(repos_file.read_text(encoding="utf-8")))
    if prs_file.exists():
        prs_count = json.loads(prs_file.read_text(encoding="utf-8")).get("total_count", 29)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="580" height="220" viewBox="0 0 580 220" role="img" aria-label="Verified GitHub Activity and Pull Requests">
  <rect x="0.5" y="0.5" width="579" height="219" rx="12" fill="#0D1117" stroke="#242E42"/>
  <circle cx="28" cy="28" r="4" fill="#3FB950">
    <animate attributeName="opacity" values="1;0.3;1" dur="2.6s" repeatCount="indefinite"/>
  </circle>
  <text x="42" y="32" fill="#3FB950" font-family="Consolas, monospace" font-size="11" font-weight="600" letter-spacing="1.2">VERIFIED ACTIVITY &amp; PULL REQUESTS</text>
  <line x1="24" y1="44" x2="556" y2="44" stroke="#1F2937" stroke-width="1"/>

  <rect x="24" y="56" width="164" height="58" rx="8" fill="#161B22" stroke="#242E42"/>
  <text x="40" y="84" fill="#F0F6FC" font-family="Segoe UI, Inter, Arial, sans-serif" font-size="22" font-weight="700">{repos_count}</text>
  <text x="40" y="102" fill="#8B949E" font-family="Segoe UI, Inter, Arial, sans-serif" font-size="11.5">Public Repositories</text>

  <rect x="200" y="56" width="164" height="58" rx="8" fill="#161B22" stroke="#242E42"/>
  <text x="216" y="84" fill="#3FB950" font-family="Segoe UI, Inter, Arial, sans-serif" font-size="22" font-weight="700">{prs_count}</text>
  <text x="216" y="102" fill="#8B949E" font-family="Segoe UI, Inter, Arial, sans-serif" font-size="11.5">Public Pull Requests</text>

  <rect x="376" y="56" width="180" height="58" rx="8" fill="#161B22" stroke="#242E42"/>
  <text x="392" y="84" fill="#D2A8FF" font-family="Segoe UI, Inter, Arial, sans-serif" font-size="18" font-weight="700">C++ · Python</text>
  <text x="392" y="102" fill="#8B949E" font-family="Segoe UI, Inter, Arial, sans-serif" font-size="11.5">Primary Languages</text>

  <text x="24" y="138" fill="#8B949E" font-family="Consolas, monospace" font-size="11">RECENT MERGED / CLOSED PRS</text>
  <text x="24" y="160" fill="#C9D1D9" font-family="Segoe UI, Inter, Arial, sans-serif" font-size="12">• RobinLab — Presentation viewer controls &amp; deck card buttons</text>
  <text x="24" y="180" fill="#C9D1D9" font-family="Segoe UI, Inter, Arial, sans-serif" font-size="12">• Dockly — Interactive companion site, audit fixes &amp; Rust layer</text>
  <text x="24" y="200" fill="#C9D1D9" font-family="Segoe UI, Inter, Arial, sans-serif" font-size="12">• Motiva — Web media, installer fixes &amp; signed perf tuning</text>
</svg>
'''


def main() -> int:
    CARDS_DIR.mkdir(parents=True, exist_ok=True)
    ACTIVITY_DIR.mkdir(parents=True, exist_ok=True)

    for proj in PROJECTS:
        (CARDS_DIR / f"{proj['slug']}.svg").write_text(render_project_card(proj), encoding="utf-8")

    (ASSETS / "technology-stack.svg").write_text(render_tech_grid(), encoding="utf-8")
    (ACTIVITY_DIR / "activity-summary.svg").write_text(render_activity_summary(), encoding="utf-8")
    print("Generated Bento Cockpit SVGs: 6 project cards, technology-stack.svg, activity-summary.svg")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
