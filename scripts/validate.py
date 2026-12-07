#!/usr/bin/env python3
"""Zero-dependency validator for gpt-image-portrait-suite."""

from __future__ import annotations

import json
import pathlib
import re
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL_ROOT = REPO_ROOT / "skills" / "gpt-image-portrait-director"

ALLOWED_FRONTMATTER_KEYS = {
    "name",
    "description",
    "license",
    "compatibility",
    "metadata",
    "allowed-tools",
}

FORBIDDEN_PATTERNS = [
    (r"chatgpt-conversation://", "Private ChatGPT conversation link"),
    (r"[A-Za-z0-9._%+-]+@(?:gmail|qq|163|126|outlook|hotmail|icloud)\.com", "Personal email address"),
    (r"C:\\Users\\", "Local Windows user path"),
    (r"/Users/[A-Za-z0-9._-]+/", "Local macOS user path"),
    (r"sk-[A-Za-z0-9]{20,}", "Potential API key"),
    (r"gh[op]_[A-Za-z0-9]{20,}", "Potential GitHub token"),
]

MANIFEST_PATHS = [
    REPO_ROOT / "plugin.json",
    REPO_ROOT / ".codex-plugin" / "plugin.json",
    REPO_ROOT / ".claude-plugin" / "plugin.json",
    REPO_ROOT / ".claude-plugin" / "marketplace.json",
    REPO_ROOT / ".agents" / "plugins" / "marketplace.json",
]


def check_manifests(errors: list[str]) -> None:
    versions = set()
    for mp in MANIFEST_PATHS:
        if not mp.exists():
            errors.append(f"Missing manifest: {mp.relative_to(REPO_ROOT)}")
            continue
        try:
            data = json.loads(mp.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in {mp.relative_to(REPO_ROOT)}: {exc}")
            continue
        if "version" in data:
            versions.add(data["version"])
        elif "metadata" in data and isinstance(data["metadata"], dict) and "version" in data["metadata"]:
            versions.add(data["metadata"]["version"])
    if len(versions) > 1:
        errors.append(f"Version mismatch across manifests: {sorted(versions)}")


def check_frontmatter(errors: list[str]) -> None:
    skill_md = SKILL_ROOT / "SKILL.md"
    if not skill_md.exists():
        errors.append("Missing SKILL.md")
        return
    text = skill_md.read_text(encoding="utf-8")
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.DOTALL)
    if not m:
        errors.append("SKILL.md missing YAML frontmatter")
        return
    fm = m.group(1)
    top_keys = [
        line.split(":", 1)[0].strip()
        for line in fm.splitlines()
        if line.strip() and not line.startswith((" ", "\t", "#")) and ":" in line
    ]
    for key in top_keys:
        if key not in ALLOWED_FRONTMATTER_KEYS:
            errors.append(f"Non-standard frontmatter key in SKILL.md: {key}")
    if "name" not in top_keys or "description" not in top_keys:
        errors.append("SKILL.md frontmatter must include 'name' and 'description'")
    name_m = re.search(r"^name:\s*([a-z0-9-]+)\s*$", fm, re.MULTILINE)
    if not name_m or name_m.group(1) != SKILL_ROOT.name:
        errors.append(f"SKILL.md name must match directory '{SKILL_ROOT.name}'")


def check_links_and_assets(errors: list[str]) -> None:
    md_files = list(REPO_ROOT.rglob("*.md"))
    link_re = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
    referenced_in_skill: set[str] = set()

    for md in md_files:
        if ".git" in md.parts or "dist" in md.parts:
            continue
        text = md.read_text(encoding="utf-8")
        for m in link_re.finditer(text):
            href = m.group(1).strip()
            if href.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = href.split("#")[0]
            if not target:
                continue
            resolved = (md.parent / target).resolve()
            if not resolved.exists():
                errors.append(f"Broken link in {md.relative_to(REPO_ROOT)}: {href}")
                continue
            try:
                rel = resolved.relative_to(SKILL_ROOT).as_posix()
                referenced_in_skill.add(rel)
            except ValueError:
                pass

    all_skill_files = {
        p.relative_to(SKILL_ROOT).as_posix()
        for p in SKILL_ROOT.rglob("*")
        if p.is_file()
    }
    allowed_unlinked = {"SKILL.md", "references/cases/index.md", "assets/licenses/shisei-cc0.txt"}
    unreferenced = sorted(all_skill_files - referenced_in_skill - allowed_unlinked)
    for u in unreferenced:
        errors.append(f"Unreferenced file inside skill: {u}")


def check_privacy_and_secrets(errors: list[str]) -> None:
    text_exts = {".md", ".json", ".txt", ".yml", ".yaml", ".py"}
    for p in REPO_ROOT.rglob("*"):
        if not p.is_file() or ".git" in p.parts or "dist" in p.parts:
            continue
        if p.name == "validate.py":
            continue
        if p.suffix.lower() not in text_exts:
            continue
        content = p.read_text(encoding="utf-8", errors="replace")
        for pat, desc in FORBIDDEN_PATTERNS:
            if re.search(pat, content):
                errors.append(f"Privacy/secret check failed ({desc}) in {p.relative_to(REPO_ROOT)}")


def main() -> int:
    errors: list[str] = []
    check_manifests(errors)
    check_frontmatter(errors)
    check_links_and_assets(errors)
    check_privacy_and_secrets(errors)

    if errors:
        print(f"VALIDATION FAILED ({len(errors)} issue(s)):")
        for e in errors:
            print(f"  - {e}")
        return 1

    skill_imgs = [
        p for p in (SKILL_ROOT / "assets").rglob("*")
        if p.is_file() and p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}
    ]
    md_count = len([p for p in SKILL_ROOT.rglob("*.md")])
    print(f"VALIDATION PASSED: {len(MANIFEST_PATHS)} manifests, {md_count} skill markdown files, {len(skill_imgs)} bundled images, 0 broken links, 0 privacy leaks.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
