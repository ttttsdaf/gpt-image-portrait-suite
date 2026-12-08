# Contributing

Contributions that improve photographic accuracy, character design craft, reference-editing reliability, or verified visual cases are welcome.

## Guiding Principles

1. **Evidence over speculation**: Distinguish between observed results from actual generated images, text-only design hypotheses, and external references. Never present an untested prompt as a verified result.
2. **Progressive loading discipline**: Keep `SKILL.md` concise and route specialized knowledge into `references/`. Avoid adding unnecessary scripts, runtimes, or dependencies.
3. **Strict asset copyright & privacy**:
   - Only commit images you generated yourself (and are willing to license under MIT) or third-party assets with an explicit permissive license (such as CC0), accompanied by license text under `assets/licenses/`.
   - Never commit real-person photographs without explicit release, copyrighted IP artwork, private conversation links, local machine paths, or personal credentials.
   - If a visual reference cannot be redistributed, contribute a **text-only visual analysis card** under `references/reference-cards/` instead.

## Adding a Visual Case

1. Check `references/visual-reference.md` to avoid duplicates.
2. Place authorized images under `skills/gpt-image-portrait-director/assets/cases/` or `assets/references/`.
3. Add a matching Markdown detail record under `references/cases/` or `references/reference-cards/` stating:
   - Source status and license
   - Original prompt or edit instruction (mark explicitly if reconstructed or unknown)
   - Concrete visual observations (including flaws/drift, not just strengths)
   - Reuse boundaries
4. Register the new entry in `references/visual-reference.md` and `ASSETS_LICENSE.md`.

## Canonical Source & Release Governance

- This repository is the **only canonical public source** for `gpt-image-portrait-suite`.
- Private suites (with personal preferences, user uploads, or local-only CLI bridges) must live in a separate local source repository and never be copied directly into public releases without passing `validate.py --mode public`.
- Installed runtime caches (e.g., `~/.codex/plugins/cache/...`) are read-only deployment artifacts. Never mutate a published version in place; always bump the version in source, validate, tag, and rebuild.

## Validation Before Opening a PR

Run the zero-dependency validation and deterministic build checks (Python 3.10+):

```bash
python scripts/validate.py --mode public
python scripts/build_release.py --mode public --check-reproducible
```

Ensure all checks pass with zero errors before submitting your pull request.
