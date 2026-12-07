# Changelog

## v1.0.2 (2026-12-07)

- Added the complete original prompt to `references/reference-cards/prism-01-spatial-collage.md` (`PRISM / 01`) and updated index/README badges accordingly.

## v1.0.1 (2026-12-07)

- Added new author-authorized editorial reference **`PRISM / 01`** (`assets/references/prism-01-spatial-collage.jpg` + structured visual analysis card `references/reference-cards/prism-01-spatial-collage.md`), bringing bundled verified visual assets to **22 images**.
- Expanded the bilingual `README.md` / `README.zh-CN.md` gallery to showcase six additional conceptual art-direction references already bundled in the suite (*Borrowed Sky*, *Cross-Section of Time*, *The 13th Comic Panel*, *Daydream Specimen*, *Beyond the Kaleidoscope*, and *PRISM / 01*).

## v1.0.0 (2026-12-07)

First public open-source release, curated and separated from the long-iterated private ChatGPT plugin **`gpt-image-portrait-suite` `v2.0.28`**.

### Highlights

- **Full core creative capability preserved**: Progressive knowledge routing (`SKILL.md` + 14 core reference guides + 50+ case and visual analysis records) covering realistic photography, editorial fashion, original anime/game character design, reference-driven editing, and post-generation critique.
- **Public / personal preference separation**: Neutralized `references/preferences.md` as a clean default baseline and added `references/preferences.example.md` so users can customize long-term aesthetic preferences without modifying core skill instructions.
- **Copyright & privacy audit**:
  - Retained **21 verified visual assets** (9 author-generated GPT Image cases, 10 author-generated editorial art-direction works with full prompts, and 2 Shisei CC0 pose references).
  - Removed 21 unverified third-party / cosplay / IP images while preserving all of their structural insights as independent text-only visual analysis cards.
  - Scrubbed all 23 private ChatGPT conversation links, personal email, real-name metadata, and private session identifiers.
  - Added `LICENSE` (MIT), `ASSETS_LICENSE.md`, and `assets/licenses/shisei-cc0.txt`.
- **Multi-host manifest compatibility**:
  - Updated root `plugin.json` (Agent Plugins 1.0) and `.codex-plugin/plugin.json` for ChatGPT and Codex.
  - Added `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, and `.agents/plugins/marketplace.json` sharing the single `skills/gpt-image-portrait-director/` source of truth.
  - Aligned `SKILL.md` frontmatter strictly to the 6 standard `agentskills.io` fields.
- **Link & packaging fixes**:
  - Linked previously unlinked case records (`guofeng-theatre`, `cosplay-observatory`, `realism-window`, `anime-stage-machinist`, `apartment-night-glamour`, `black-tights-lapel-edit`) from `styles.md` and `visual-reference.md`.
  - Added zero-dependency `scripts/validate.py` and `scripts/build_release.py` to produce clean `.zip` (ChatGPT upload) and `.tar.gz` (Codex-compatible) release packages.
