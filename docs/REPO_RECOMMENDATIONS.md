# GitHub Profile Architecture & Repository Recommendations

## 1. GitHub Profile Capabilities: What Can and Cannot Be Customized

- **README-controlled (`guptaji0358/guptaji0358`)**: Hero banner, navigation anchors, curated project cards (`assets/project-cards/*.svg`), verified activity snapshot (`assets/activity/activity-summary.svg`), PR highlights, and contact links.
- **Native GitHub UI (cannot be restyled via Markdown/SVG)**: Profile sidebar (avatar, bio, followers), native Pinned Repositories grid, Contribution Calendar heatmap, and native Pull Requests / Issues tabs.
- **Complementary approach**: Custom SVG project cards and the activity summary SVG provide a unified dark-theme visual hierarchy in the profile README while linking directly to the native GitHub pages.

## 2. Recommended Pinned Repositories (6 Slots)

Ordered by maturity, architectural depth, and variety across C++ desktop, Python tooling, and offline-first AI:

1. **Motiva** (`C++`) — Native Windows live-wallpaper engine (`v2.0.0`) using Qt 6, Win32, and DirectComposition.
2. **Dockly** (`C++`) — GPU-rendered Windows launcher and shortcut hub (`Qt Quick / QML`, `GLSL`, `SQLite`).
3. **Code-Lens** (`Python`) — Precision line and symbol search (`PySide6` desktop app + CLI).
4. **Pixelbridge** (`C++`) — Offline Windows QR desktop app and CLI (`qrs_cli.exe`).
5. **RESORA** (`C++` / `Python`) — Read-only Windows image resolution analyzer with EXIF classification.
6. **Voicely** (`Python`) — Offline-first speech engine (`Kokoro-82M ONNX` + opt-in Gemini speech).

## 3. Recommendations for Individual Repositories

During inspection via GitHub REST API, all 8 target repositories (`Motiva`, `Dockly`, `Code-Lens`, `Pixelbridge`, `RESORA`, `Voicely`, `RobinLab`, `TaskNest`) currently have **no GitHub repository description (`description: null`)**.

Recommended next steps (not applied automatically, per scope):
- Add concise 1-line **Descriptions** in each repository's GitHub Settings (so native Pinned Repositories cards are informative).
- Add **Topics** (e.g., `cpp`, `qt6`, `windows`, `python`, `pyside6`, `desktop-app`, `onnx`) for discoverability.
- Align each repository's top-level `README.md` banner/header with the `#0D1117` dark-theme palette used here.
