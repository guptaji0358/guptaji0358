# Profile Design & Architecture

## Visual Identity
- **Theme:** Dark GitHub-native palette (`#0B0F17` – `#0D1117` base, `#131924` card surfaces, `#242E42` subtle borders).
- **Accents:** Restrained blue (`#58A6FF`) and violet (`#7C5CFF`) with semantic green (`#3FB950`) and amber (`#D29922`) reserved for stack categorization.
- **Typography:** System UI sans-serif (`-apple-system`, `Segoe UI`, `Helvetica`, `Arial`) paired with monospace (`ui-monospace`, `SFMono-Regular`, `Consolas`) for technical identifiers.

## Custom SVG Assets
1. `assets/profile-banner.svg` (`1200x320`): Hero identity banner with subtle grid, restrained radial glow, and a minimal code-style focus block.
2. `assets/section-divider.svg` (`1200x24`): Minimalist horizontal rule with centered accent node.
3. `assets/technology-stack.svg` (`1200x210`): Four-column card layout grouping Systems & Desktop, Python & Applications, AI & Speech, and Web & Tooling.

## External Integrations & Fallbacks
- **Provider:** `github-readme-stats.vercel.app` (public endpoints for user stats and top languages, no tokens or secrets).
- **Reliability:** External hosted services can experience rate limits or cold starts. A direct fallback link to `https://github.com/guptaji0358?tab=repositories` is included immediately below the widgets.

## Automation
- `scripts/update_profile.py` uses only the Python 3.9+ standard library to validate SVG XML structure, dimensions, and local README asset references.
- `.github/workflows/profile-preview.yml` runs on manual dispatch (`workflow_dispatch`) or pull requests touching `README.md`, `assets/**`, or `scripts/**`, and uploads a `profile-preview` artifact without modifying the repository.
