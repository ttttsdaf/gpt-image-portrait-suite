# GPT Image Portrait Director (`gpt-image-portrait-suite`)

English | [简体中文](README.zh-CN.md)

**A visual direction plugin and Agent Skill suite for portrait photography, original anime/game character design, reference-driven image editing, and post-generation critique.**

Instead of dumping a static list of prompt templates, this suite operates like an art director: it determines camera placement, physical weight and contact points, garment construction, lighting motivation, and reference roles—loading specialized knowledge progressively only when the shot calls for it, then inspecting actual outputs to diagnose and fix drift.

---

## Selected Works

All images below are author-generated works bundled in this repository (see [`ASSETS_LICENSE.md`](ASSETS_LICENSE.md)), illustrating the six core directions the suite handles.

| Cinematic Realism — Morning Platform | Editorial Fashion — Burgundy Satin |
| :---: | :---: |
| ![Morning Platform](skills/gpt-image-portrait-director/assets/cases/cinema-platform.jpg) | ![Editorial Burgundy](skills/gpt-image-portrait-director/assets/cases/editorial-burgundy.jpg) |
| Native 16:9 depth staging, blue-hour ambience balanced against a practical warm lantern. ([Case](skills/gpt-image-portrait-director/references/cases/cinema-platform.md)) | Weight-bearing hand contact on chair back, directional warm rim light, controlled satin speculars. ([Case](skills/gpt-image-portrait-director/references/cases/editorial-burgundy.md)) |

| Original Game Character — Crimson Gothic Queen | Reference-Driven Character Swap — Neon Rain |
| :---: | :---: |
| ![Crimson Gothic Queen](skills/gpt-image-portrait-director/assets/cases/crimson-gothic-queen.webp) | ![Neon Rain Supercar Queen](skills/gpt-image-portrait-director/assets/cases/neon-rain-supercar-queen.png) |
| Low-angle silhouette clarity, oversized prop balance, layered fabric & metallic motif repetition. ([Case](skills/gpt-image-portrait-director/references/cases/crimson-gothic-queen.md)) | Replaced subject with an original anime character while locking base pose, scissor-door framing, and wet reflections. ([Case](skills/gpt-image-portrait-director/references/cases/neon-rain-supercar-queen.md)) |

| Editorial Art Direction — `BIO//ERROR` | Extreme Perspective — Obsidian Storm |
| :---: | :---: |
| ![BIO//ERROR](skills/gpt-image-portrait-director/assets/references/bio-error-editorial.webp) | ![Obsidian Storm](skills/gpt-image-portrait-director/assets/references/obsidian-storm.webp) |
| Theme-driven mixed-media layout, foreground/background chrome helix interleaving, archival typography. ([Card & Prompt](skills/gpt-image-portrait-director/references/reference-cards/bio-error-editorial.md)) | Ground-level wide-angle foreshortening, calm subject contrasting against high-velocity specular crystal hem. ([Card & Prompt](skills/gpt-image-portrait-director/references/reference-cards/obsidian-storm.md)) |

### Conceptual & Mixed-Media Reference Series

| Borrowed Sky | Cross-Section of Time |
| :---: | :---: |
| ![Borrowed Sky](skills/gpt-image-portrait-director/assets/references/borrowed-sky.webp) | ![Cross-Section of Time](skills/gpt-image-portrait-director/assets/references/cross-section-of-time.webp) |
| Monumental rectangular sky canopy, negative space, scale contrast & shallow water reflection. ([Card & Prompt](skills/gpt-image-portrait-director/references/reference-cards/borrowed-sky.md)) | Diagonal transparent glass discs sequencing a rose lifecycle with prismatic caustics. ([Card & Prompt](skills/gpt-image-portrait-director/references/reference-cards/cross-section-of-time.md)) |

| The 13th Comic Panel | Daydream Specimen |
| :---: | :---: |
| ![The 13th Comic Panel](skills/gpt-image-portrait-director/assets/references/thirteenth-comic-panel.webp) | ![Daydream Specimen](skills/gpt-image-portrait-director/assets/references/daydream-specimen.webp) |
| Torn monochrome manga panels breaking into a sunlit coastal horizon with reverse color trails. ([Card & Prompt](skills/gpt-image-portrait-director/references/reference-cards/thirteenth-comic-panel.md)) | Top-down flat-lay blending raw paper grain, pencil ridges, impasto ocean & botanicals. ([Card & Prompt](skills/gpt-image-portrait-director/references/reference-cards/daydream-specimen.md)) |

| Beyond the Kaleidoscope | Spatial Collage — `PRISM / 01` |
| :---: | :---: |
| ![Beyond the Kaleidoscope](skills/gpt-image-portrait-director/assets/references/beyond-the-kaleidoscope.webp) | ![PRISM / 01](skills/gpt-image-portrait-director/assets/references/prism-01-spatial-collage.jpg) |
| Multi-scale portrait slices across glass facets, monumental iris & sharp black occlusion. ([Card & Prompt](skills/gpt-image-portrait-director/references/reference-cards/beyond-the-kaleidoscope.md)) | Extreme wide-angle reaching hand, iridescent star prism & fractured multi-space collage. ([Card & Prompt](skills/gpt-image-portrait-director/references/reference-cards/prism-01-spatial-collage.md)) |

### Painterly Atmosphere & Poetic Illustration Series

| Clouds Over Her Shoulder | White Studio — Spring Breeze |
| :---: | :---: |
| ![Clouds Over Her Shoulder](skills/gpt-image-portrait-director/assets/references/clouds-over-her-shoulder.webp) | ![White Studio](skills/gpt-image-portrait-director/assets/references/painterly-atmosphere-three-studies-spring-studio.webp) |
| Expansive 16:9 coastal meadow, sculptural impasto cumulus, wind-swept silhouette & open sky negative space. ([Card & Prompt](skills/gpt-image-portrait-director/references/reference-cards/clouds-over-her-shoulder.md)) | High-key ivory-and-celadon palette, sheer curtains catching spring wind, gouache brushwork & soft directional flow. ([Card & Prompt](skills/gpt-image-portrait-director/references/reference-cards/painterly-atmosphere-three-studies.md#白色画室)) |

| Summer Wind Through the Old Station | Spring at the Foot of Snow Mountains |
| :---: | :---: |
| ![Old Station](skills/gpt-image-portrait-director/assets/references/summer-wind-old-station.webp) | ![Snow Mountains](skills/gpt-image-portrait-director/assets/references/spring-at-the-foot-of-snow-mountains.webp) |
| Unified dappled canopy shadow across figure, wooden bench & sunlit tracks receding to distant ridges. ([Card & Prompt](skills/gpt-image-portrait-director/references/reference-cards/summer-wind-old-station.md)) | Lavender echoes linking snow peaks, meadow flowers & skirt folds alongside a winding glacier stream. ([Card & Prompt](skills/gpt-image-portrait-director/references/reference-cards/spring-at-the-foot-of-snow-mountains.md)) |

| Dusk Sea Breeze | Rainy Night — Last Tram |
| :---: | :---: |
| ![Dusk Sea Breeze](skills/gpt-image-portrait-director/assets/references/painterly-atmosphere-three-studies-blue-sea.webp) | ![Rainy Night Last Tram](skills/gpt-image-portrait-director/assets/references/painterly-atmosphere-three-studies-last-tram.webp) |
| Deep ultramarine sea planes sliced by a vermilion jacket and ribbon against a narrow dusk horizon. ([Card & Prompt](skills/gpt-image-portrait-director/references/reference-cards/painterly-atmosphere-three-studies.md#蓝色海风)) | Low-key teal-and-charcoal interior depth, rain-streaked bokeh windows & quiet late-night intimacy. ([Card & Prompt](skills/gpt-image-portrait-director/references/reference-cards/painterly-atmosphere-three-studies.md#雨夜电车)) |

### Thematic Spectacle & Natural Fantasy Illustration Series

| Deep Sea Lost Starlight | Midnight Blooming Neon Orchid |
| :---: | :---: |
| ![Deep Sea Lost Starlight](skills/gpt-image-portrait-director/assets/references/deep-sea-lost-starlight.webp) | ![Midnight Blooming Neon Orchid](skills/gpt-image-portrait-director/assets/references/midnight-blooming-neon-orchid.webp) |
| Bioluminescent jellyfish acting as both environment light source and garment structure against deep indigo. ([Card & Prompt](skills/gpt-image-portrait-director/references/reference-cards/deep-sea-lost-starlight.md)) | Dark midnight plum grounding neon magenta and emerald orchid-moth lighting with distinct character expression. ([Card & Prompt](skills/gpt-image-portrait-director/references/reference-cards/midnight-blooming-neon-orchid.md)) |

| Raising the Sun in Ink | She Heard the Color of Light |
| :---: | :---: |
| ![Raising the Sun in Ink](skills/gpt-image-portrait-director/assets/references/ink-goldfish-abstract-fluid.webp) | ![She Heard the Color of Light](skills/gpt-image-portrait-director/assets/references/iridescent-dragonfly-optical-space.webp) |
| Abstract fluid ink wave and golden fish S-curve composing the environment directly with warm negative space. ([Card & Prompt](skills/gpt-image-portrait-director/references/reference-cards/ink-goldfish-abstract-fluid.md)) | Monumental translucent dragonfly wing foreground, deep peacock-teal ground & shared iridescent optical language. ([Card & Prompt](skills/gpt-image-portrait-director/references/reference-cards/iridescent-dragonfly-optical-space.md)) |

| Rain Stopped in Her Eyes | She Stole the Colors of Dusk |
| :---: | :---: |
| ![Rain Stopped in Her Eyes](skills/gpt-image-portrait-director/assets/references/natural-fantasy-triptych-rain-in-her-eyes.webp) | ![She Stole the Colors of Dusk](skills/gpt-image-portrait-director/assets/references/natural-fantasy-triptych-dusk-thief.webp) |
| After-rain garden brushwork benchmark with cool Eastern character styling, umbrella framing & painterly restraint. ([Card & Prompt](skills/gpt-image-portrait-director/references/reference-cards/natural-fantasy-triptych.md)) | Playful freckled character merging flowing skirt edges directly into crescent twilight clouds and warm-cool dusk hues. ([Card & Prompt](skills/gpt-image-portrait-director/references/reference-cards/natural-fantasy-triptych.md)) |

---

## What Makes This Different From a Prompt List

- **Director-level visual judgment**: Starts from purpose, visual focal point, camera geometry, weight/contact physics, and motivated light sources rather than stacking buzzwords.
- **Photography, pose, lighting & garment craft**: Separate domain modules for [cinematography & direction](skills/gpt-image-portrait-director/references/direction.md), [pose mechanics](skills/gpt-image-portrait-director/references/pose-design.md), [garment construction](skills/gpt-image-portrait-director/references/outfit-design.md), [facial baselines](skills/gpt-image-portrait-director/references/face-baselines.md), and [six rendering routes](skills/gpt-image-portrait-director/references/styles.md).
- **Original anime & game character design**: Builds silhouette clarity, occupation-driven props, articulated armor/fabric joins, and multi-character differentiation ([Character Design](skills/gpt-image-portrait-director/references/game-character-design.md)).
- **Indexed visual asset & mechanism libraries**: Searchable [Visual Asset Index](skills/gpt-image-portrait-director/references/visual-reference.md) with 39 verified bundled images (37 author-generated works + 2 CC0 pose references) plus 26+ structured text-only visual analysis cards, paired with a problem-first [Visual Mechanisms Index](skills/gpt-image-portrait-director/references/visual-mechanisms.md) for cross-theme technique lookup without premature template lock-in.
- **Role-based reference editing & cross-theme transfer**: Explicitly assigns what each input image controls (base lock, pose, outfit, lighting, local region edit), transfers visual mechanisms across subjects/media, provides evidence-grounded image breakdown, and handles cross-host image reading fallbacks ([Reference & Editing](skills/gpt-image-portrait-director/references/reference-edit.md)).
- **Output critique & targeted repair**: Inspects actual generated images for facial drift, joint/hand anatomy, fabric seams, lighting mismatch, action/mood ambiguity, and edit bleed before recommending single-variable fixes without chaining drift across drafts ([Quality Diagnosis](skills/gpt-image-portrait-director/references/portrait-quality.md)).
- **Cleanly separated personal preferences**: Ships with a neutral public baseline in [`preferences.md`](skills/gpt-image-portrait-director/references/preferences.md) and a customization template in [`preferences.example.md`](skills/gpt-image-portrait-director/references/preferences.example.md).

---

## Progressive Knowledge Architecture

Only `SKILL.md` is loaded up front; specialized modules and individual cases are read on demand for the current task:

```text
gpt-image-portrait-suite/
├── plugin.json                              # Agent Plugins 1.0 manifest (ChatGPT / Codex)
├── .codex-plugin/plugin.json                # Codex compatibility manifest
├── .claude-plugin/{plugin,marketplace}.json # Claude Code plugin & marketplace manifests
├── .agents/plugins/marketplace.json         # Agent Plugins marketplace manifest
└── skills/gpt-image-portrait-director/
    ├── SKILL.md                             # Core directing rules & progressive routing
    ├── references/
    │   ├── direction.md                     # Photography, camera, lighting & composition
    │   ├── game-character-design.md         # Original anime/game character craft
    │   ├── reference-edit.md                # Multi-image roles, swap, outfit & local edits
    │   ├── portrait-quality.md              # Post-generation diagnosis & drift repair
    │   ├── styles.md / flat-color.md        # Six rendering routes + flat/cel coloring guide
    │   ├── pose-design.md / outfit-design.md / face-baselines.md / bold-direction.md
    │   ├── preferences.md                   # Neutral default (edit for personal taste)
    │   ├── preferences.example.md           # Personalization examples
    │   ├── visual-reference.md              # Master searchable asset & case index
    │   ├── visual-mechanisms.md             # Problem-first cross-theme visual mechanisms index
    │   ├── sources.md                       # Upstream attributions & study links
    │   ├── cases/                           # Verified generation & edit case logs
    │   └── reference-cards/                 # Art-direction cards & text-only analyses
    └── assets/
        ├── cases/                           # 9 author-generated case outputs
        ├── references/                      # 28 editorial, painterly & fantasy works + 2 CC0 pose refs
        └── licenses/                        # Upstream MIT & CC0 license texts
```

---

## Installation

Choose the method that matches your host:

### 1. ChatGPT Plugin (Recommended for End-to-End Image Generation)

- **Upload `.zip` release package**: Download `gpt-image-portrait-suite-v1.3.0.zip` from [GitHub Releases](https://github.com/ttttsdaf/gpt-image-portrait-suite/releases) and upload it in ChatGPT Plugin Management (**Upload plugin**).
- **Import from GitHub Marketplace** (Team / Enterprise): Add `https://github.com/ttttsdaf/gpt-image-portrait-suite` via **Admin → Plugins → Import marketplace**.

### 2. OpenAI Codex (CLI / Desktop / IDE)

```bash
codex plugin marketplace add ttttsdaf/gpt-image-portrait-suite
```

Or download `gpt-image-portrait-suite-v1.3.0.tar.gz` from Releases, or copy `skills/gpt-image-portrait-director` into `.agents/skills/`.

### 3. Claude Code

```text
/plugin marketplace add ttttsdaf/gpt-image-portrait-suite
/plugin install gpt-image-portrait-suite@gpt-image-portrait-suite
```

### 4. Universal Agent Skills CLI (Codex, Claude Code, Cursor, Antigravity, etc.)

```bash
npx skills add ttttsdaf/gpt-image-portrait-suite --skill gpt-image-portrait-director
```

---

## Usage Examples

- **Photorealistic portrait**: *"Direct a 16:9 cinematic portrait of a woman waiting at a rainy morning train platform with a brass lantern, blue-hour skylight and warm practical fill. Generate it directly."*
- **Original game character**: *"Design an original adult fantasy character — a deep-sea cartographer with silhouette-defining gear, layered matte and translucent fabrics, and an active pose. Give me the art direction and generate a 3:4 illustration."*
- **Reference-driven character swap**: *"Use the attached image as the base lock for pose, camera angle, and rain-soaked car lighting, and replace the character with an original silver-haired cybernetic courier."*
- **Local edit with drift control**: *"Keep everything in Image 1 unchanged except replacing the silver circular lapel pin with an enamel cobalt triangle of the same size following the lapel fold."*
- **Post-generation diagnosis**: *"Diagnose the attached portrait for hand anatomy, lighting consistency, and outfit seam issues, then write a targeted single-variable fix prompt."*

---

## Host Compatibility Boundary

Being able to load `SKILL.md` does **not** mean every host can read bundled images or generate images natively:

| Capability | ChatGPT Plugin | Codex | Claude Code | Other Agent Skills Hosts |
|---|:---:|:---:|:---:|:---:|
| Skill loading & progressive references | Yes | Yes | Yes | Yes |
| Local access to bundled `assets/` | Work / Hosted Shell (attach manually in Web Chat) | Yes (`view_image` / `-i`) | Yes (multimodal `Read`) | Depends on host |
| Native GPT Image generation & editing | Yes | Yes (`image_gen`) | No (prompts, breakdown & critique; pair with external MCP/CLI) | Depends on host |

See [`COMPATIBILITY.md`](COMPATIBILITY.md) for the full compatibility matrix and verification status.

---

## Personalization

To tailor default framing, lighting mood, preferred reference cases, or recurring avoid-lists without touching core instructions, edit [`skills/gpt-image-portrait-director/references/preferences.md`](skills/gpt-image-portrait-director/references/preferences.md) using [`preferences.example.md`](skills/gpt-image-portrait-director/references/preferences.example.md) as a guide.

---

## License & Asset Governance

- **Skill, documentation & scripts**: [MIT License](LICENSE) (`Copyright (c) 2026 ttttsdaf`).
- **Visual assets & upstream attributions**: Documented item-by-item in [`ASSETS_LICENSE.md`](ASSETS_LICENSE.md). Unverified third-party images from the private development baseline (`v2.0.28`–`v2.0.47`) were excluded before publication and retained only as independent text-only visual analysis cards.
