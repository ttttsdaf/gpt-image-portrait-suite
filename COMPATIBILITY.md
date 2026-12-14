# Host Compatibility Matrix

Being able to **load a Skill** does not automatically mean a host can **view bundled reference images** or **generate/edit images natively**. This matrix separates all three capability layers honestly.

## Capability Layers

| Host / Runtime | 1. Skill Loading & Progressive References | 2. Bundled Reference Image Access (`assets/`) | 3. Native Image Generation & Editing | Recommended Usage |
|---|---|---|---|---|
| **ChatGPT Plugin** (Chat / Work) | Supported via `plugin.json` (Agent Plugins 1.0) + `.zip` upload or Marketplace import | **Work / Hosted Shell**: can inspect bundled `assets/`. **Pure Web/Mobile Chat**: cannot browse local disk paths directly; attach reference images in chat or rely on text cards. | **Native GPT Image** (depends on subscription & workspace policy) | Primary full-workflow host: directing, generating, editing, and diagnosing portraits end-to-end. |
| **OpenAI Codex** (CLI / Desktop / IDE) | Supported via `plugin.json`, `.codex-plugin/plugin.json`, `.agents/plugins/marketplace.json`, or `.agents/skills/` | Full local file access; inspect with `view_image` or attach with `-i / --image` before image generation (up to 5 reference images per call). | **Native `image_gen` (`gpt-image-2`)** on eligible plans | Full local workflow with direct reference inspection and generation. |
| **Claude Code** (CLI / IDE) | Supported via `.claude-plugin/plugin.json` & `.claude-plugin/marketplace.json` or `npx skills add` | Full local file access via multimodal `Read` tool (can inspect bundled `assets/` and diagnose user-provided images). | **No native image generation**. Outputs copy-ready prompts, reference breakdowns, and critique—or pairs with an external image MCP / CLI. | Prompt art-direction, visual feature extraction, output critique, or paired with an external image generator. |
| **Other Agent Skills Hosts** (Antigravity, Cursor, Windsurf, etc.) | Supported via standard `SKILL.md` (`agentskills.io` 6-field frontmatter) and `npx skills add` | Depends on host file/vision tools (e.g., Antigravity supports local image reading and passing image paths). | Depends on host (most coding IDEs require an external image tool/MCP; hosts with built-in image tools can generate directly). | Prompt direction, reference indexing, and diagnosis; generation when host provides an image tool. |

## Verification Status (`v1.3.0`)

- **Verified in this release**:
  - `SKILL.md` frontmatter uses only standard fields from the 6-field `agentskills.io` schema (`name`, `description`, `license`, `metadata`) with no proprietary keys that cause rejection on strict validators (such as `claude.ai` uploads).
  - All JSON manifests (`plugin.json`, `.codex-plugin/plugin.json`, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `.agents/plugins/marketplace.json`) validated for syntax, schema fields, and relative paths.
  - All 86 skill Markdown files (including the new `references/visual-mechanisms.md`) and 39 bundled images verified for zero broken local links/anchors, zero unreferenced assets, and zero privacy leaks.
  - Release `.zip` and `.tar.gz` archives verified by deterministic reproducibility checks, clean extraction, and re-validation.
- **Not verified in local CLI environment**:
  - Live upload to the ChatGPT Web Admin Portal and live `image_gen` calls inside ChatGPT Web / Codex Cloud cannot be executed from this offline build environment. Behavior in ChatGPT / Codex relies on the verified private `v2.0.28`–`v2.0.121` baseline plus Agent Plugins 1.0 manifest alignment.
