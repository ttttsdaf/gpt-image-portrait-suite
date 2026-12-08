# Changelog

## v1.2.2 (2026-12-08)

- **Intent-based reference timing & lightweight creative ideation principles** (zero new skills or files, single-call):
  - Updated `SKILL.md` to route reference-case lookup by user creative intent: explicit case/style/editing/conventional portrait requests keep the existing lookup path, while novelty-seeking original concept requests establish the core visual concept first before selectively consulting 1–2 guides or local references for lighting, materials, and detail polish (preserving access to domain knowledge and `preferences.md`).
  - Added 3 concise, non-formulaic creative ideation principles to `references/styles.md` (independent concept first, positive-only avoidance of obvious clichés, and single-frame readability / physical feasibility self-check).

## v1.2.1 (2026-12-08)

- **Governance, validation & deterministic release hardening** (creative core, preferences, and bundled 39-image gallery preserved unchanged):
  - Upgraded `scripts/validate.py` with GitHub-compatible Markdown heading anchor verification, bare image path rejection, image header magic checks, `SKILL.md` version consistency, strict `ASSETS_LICENSE.md` 1:1 coverage, and explicit blocking of private-only files (`codex-native-image-bridge.md`, etc.) from public releases.
  - Upgraded `scripts/build_release.py` for deterministic, byte-reproducible `.zip` and `.tar.gz` archives (normalized LF text endings, fixed timestamps/permissions/sorting, `SHA256SUMS.txt`, and `--check-reproducible` verification).
  - Added GitHub Actions CI workflow (`.github/workflows/validate.yml`) running validation and reproducibility checks on push, PR, and release tags.
  - Added scoped lookup discipline in `SKILL.md` to prevent broad recursive searches across plugin cache roots and linked `assets/licenses/shisei-cc0.txt` directly from `references/sources.md`.
  - Documented canonical source separation and no-in-place-mutation policy in `CONTRIBUTING.md`.

## v1.2.0 (2026-12-08)

- **Added 9 author-generated Thematic Spectacle, Natural Fantasy & Diagnostic references** (all with complete original prompts), expanding verified bundled visual assets from 30 to **39 images**:
  - *Deep Sea Lost Starlight* (`deep-sea-lost-starlight.webp` + card)
  - *Midnight Blooming Neon Orchid* (`midnight-blooming-neon-orchid.webp` + card)
  - *Raising the Sun in Ink* (`ink-goldfish-abstract-fluid.webp` + card)
  - *She Heard the Color of Light* (`iridescent-dragonfly-optical-space.webp` + card with hand-anatomy note)
  - *Natural Fantasy Triptych* (`cloud-lark-dawn`, `rain-in-her-eyes`, `dusk-thief` + card)
  - *Natural Fantasy — Summer Sea Letter* (`natural-fantasy-summer-sea-letter.webp` + card)
  - *Aurora Dreamer (Negative Diagnostic Reference)* (`anime-fantasy-negative-aurora-dreamer.webp` + card with original & revised prompts)
- **Added 1 text-only long-term style baseline card** (`anime-life-cinematic-eight.md`) without bundling unverified third-party images, following `ASSETS_LICENSE.md`.
- **Expanded progressive routing** in `references/styles.md`, `references/visual-reference.md`, `references/sources.md`, and `anime-fantasy-eight-themes.md`.
- Expanded bilingual `README.md` / `README.zh-CN.md` galleries, updated `ASSETS_LICENSE.md`, `COMPATIBILITY.md`, and rebuilt clean `v1.2.0` release archives.

## v1.1.0 (2026-12-08)

- **Added 8 author-generated Painterly Atmosphere & Poetic Illustration references** (all with complete original prompts), expanding verified bundled visual assets from 22 to **30 images**:
  - *Clouds Over Her Shoulder* (`clouds-over-her-shoulder.webp` + card)
  - *Summer Wind Through the Old Station* (`summer-wind-old-station.webp` + card)
  - *Spring at the Foot of Snow Mountains* (`spring-at-the-foot-of-snow-mountains.webp` + card)
  - *Painterly Atmosphere — Three Studies* (`spring-studio`, `blue-sea`, `last-tram` + card)
  - *Moonlight Sleeps Among Flowers* (`moonlight-sleeps-among-flowers.webp` + card with hand-anatomy revision)
  - *Jade Lotus Courtyard* (`jade-lotus-courtyard.webp` + card with brushwork & anatomy critique)
- **Added new flat/cel-coloring craft guide** (`references/flat-color.md`) linked from `styles.md` and `visual-reference.md`.
- **Added 3 text-only visual analysis cards** (`prism-space-quartet.md`, `painterly-atmosphere-quartet.md`, `anime-fantasy-eight-themes.md`) without bundling unverified/promptless third-party images, following `ASSETS_LICENSE.md`.
- Expanded bilingual `README.md` / `README.zh-CN.md` galleries with the new Painterly Atmosphere series and updated `ASSETS_LICENSE.md` and release archives.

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
