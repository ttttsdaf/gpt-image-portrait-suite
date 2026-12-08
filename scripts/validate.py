#!/usr/bin/env python3
"""Zero-dependency validator for gpt-image-portrait-suite (public & private modes)."""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
import unicodedata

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

FORBIDDEN_PATTERNS_PUBLIC = [
    (r"chatgpt-conversation://", "Private ChatGPT conversation link"),
    (r"[A-Za-z0-9._%+-]+@(?:gmail|qq|163|126|outlook|hotmail|icloud)\.com", "Personal email address"),
    (r"(?i)[a-z]:[/\\]users[/\\]", "Local Windows user path"),
    (r"/Users/[A-Za-z0-9._-]+/", "Local macOS user path"),
    (r"/home/[A-Za-z0-9._-]+/", "Local Linux user path"),
    (r"(?<![A-Za-z0-9_-])sk-(?:proj-|svcacct-)?[A-Za-z0-9]{20,}", "Potential API key"),
    (r"gh[op]_[A-Za-z0-9]{20,}", "Potential GitHub token"),
    (r"github_pat_[A-Za-z0-9_]{20,}", "Potential GitHub PAT"),
]

FORBIDDEN_PATTERNS_PRIVATE = [
    (r"(?<![A-Za-z0-9_-])sk-(?:proj-|svcacct-)?[A-Za-z0-9]{20,}", "Potential API key"),
    (r"gh[op]_[A-Za-z0-9]{20,}", "Potential GitHub token"),
    (r"github_pat_[A-Za-z0-9_]{20,}", "Potential GitHub PAT"),
]

PRIVATE_ONLY_FILES_FORBIDDEN_IN_PUBLIC = {
    "references/codex-native-image-bridge.md",
    "scripts/codex_image_bridge.py",
    "references/asset-registry.json",
}

PUBLIC_MANIFEST_PATHS = [
    REPO_ROOT / "plugin.json",
    REPO_ROOT / ".codex-plugin" / "plugin.json",
    REPO_ROOT / ".claude-plugin" / "plugin.json",
    REPO_ROOT / ".claude-plugin" / "marketplace.json",
    REPO_ROOT / ".agents" / "plugins" / "marketplace.json",
]

PRIVATE_MANIFEST_PATHS = [
    REPO_ROOT / "plugin.json",
    REPO_ROOT / ".codex-plugin" / "plugin.json",
]

IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp"}


def github_slug(heading: str) -> str:
    """Approximate GitHub Markdown heading anchor slug (preserving double hyphens)."""
    s = heading.strip().lower()
    # Strip inline markdown links [text](url) -> text
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"[`*_~]", "", s)
    out: list[str] = []
    for ch in s:
        if ch == " ":
            out.append("-")
        elif ch == "-" or ch == "_":
            out.append(ch)
        else:
            cat = unicodedata.category(ch)
            if cat[0] in ("L", "N"):
                out.append(ch)
    return "".join(out)


def extract_anchors(md_text: str) -> set[str]:
    anchors: set[str] = set()
    counts: dict[str, int] = {}
    in_fence = False
    for line in md_text.splitlines():
        if re.match(r"^\s*```", line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = re.match(r"^\s{0,3}#{1,6}\s+(.*?)\s*#*\s*$", line)
        if not m:
            continue
        base = github_slug(m.group(1))
        if not base:
            continue
        idx = counts.get(base, 0)
        counts[base] = idx + 1
        anchors.add(base if idx == 0 else f"{base}-{idx}")
    return anchors


def check_image_magic(path: pathlib.Path, errors: list[str]) -> None:
    try:
        header = path.read_bytes()[:16]
    except OSError as exc:
        errors.append(f"Unreadable image {path.relative_to(REPO_ROOT)}: {exc}")
        return
    ext = path.suffix.lower()
    if len(header) < 12:
        errors.append(f"Empty or truncated image: {path.relative_to(REPO_ROOT)}")
        return
    if ext in {".jpg", ".jpeg"} and not header.startswith(b"\xff\xd8\xff"):
        errors.append(f"Invalid JPEG header: {path.relative_to(REPO_ROOT)}")
    elif ext == ".png" and not header.startswith(b"\x89PNG\r\n\x1a\n"):
        errors.append(f"Invalid PNG header: {path.relative_to(REPO_ROOT)}")
    elif ext == ".webp" and not (header[:4] == b"RIFF" and header[8:12] == b"WEBP"):
        errors.append(f"Invalid WEBP header: {path.relative_to(REPO_ROOT)}")


def check_manifests(mode: str, errors: list[str]) -> str | None:
    manifest_paths = PUBLIC_MANIFEST_PATHS if mode == "public" else PRIVATE_MANIFEST_PATHS
    versions: set[str] = set()
    for mp in manifest_paths:
        if not mp.exists():
            errors.append(f"Missing manifest: {mp.relative_to(REPO_ROOT)}")
            continue
        try:
            data = json.loads(mp.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in {mp.relative_to(REPO_ROOT)}: {exc}")
            continue
        if not isinstance(data, dict) or not data.get("name"):
            errors.append(f"Manifest missing 'name': {mp.relative_to(REPO_ROOT)}")
        found_ver = False
        if "version" in data:
            versions.add(str(data["version"]))
            found_ver = True
        elif isinstance(data.get("metadata"), dict) and "version" in data["metadata"]:
            versions.add(str(data["metadata"]["version"]))
            found_ver = True
        for p in data.get("plugins", []):
            if isinstance(p, dict) and "version" in p:
                versions.add(str(p["version"]))
                found_ver = True
        rel_mp = mp.relative_to(REPO_ROOT).as_posix()
        if not found_ver and rel_mp != ".agents/plugins/marketplace.json":
            errors.append(f"Manifest missing 'version': {rel_mp}")
    if len(versions) != 1:
        errors.append(f"Version mismatch or missing across manifests: {sorted(versions)}")
        return None
    return next(iter(versions))


def check_frontmatter(mode: str, manifest_version: str | None, errors: list[str]) -> None:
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
    if mode == "public" and manifest_version:
        ver_m = re.search(r'^\s+version:\s*"?([0-9]+\.[0-9]+\.[0-9]+)"?\s*$', fm, re.MULTILINE)
        if not ver_m or ver_m.group(1) != manifest_version:
            errors.append(
                f"SKILL.md metadata.version ({ver_m.group(1) if ver_m else 'missing'}) "
                f"does not match manifest version ({manifest_version})"
            )


def check_links_and_assets(mode: str, errors: list[str]) -> int:
    md_files = [
        p
        for p in REPO_ROOT.rglob("*.md")
        if ".git" not in p.parts and "dist" not in p.parts
    ]
    anchor_cache: dict[pathlib.Path, set[str]] = {}
    for md in md_files:
        anchor_cache[md.resolve()] = extract_anchors(md.read_text(encoding="utf-8"))

    link_re = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
    bare_img_re = re.compile(r"文件：\s*`assets/[^`]+`")
    referenced_in_skill: set[str] = set()
    private_conv_links = 0

    for md in md_files:
        text = md.read_text(encoding="utf-8")
        if bare_img_re.search(text):
            errors.append(f"Bare image path (not a Markdown link) in {md.relative_to(REPO_ROOT)}")

        for m in link_re.finditer(text):
            href = m.group(1).strip()
            if href.startswith(("http://", "https://", "mailto:")):
                continue
            if href.startswith("chatgpt-conversation://"):
                private_conv_links += 1
                if mode == "public":
                    errors.append(f"Private conversation link in {md.relative_to(REPO_ROOT)}: {href}")
                continue
            if "#" in href:
                target_part, fragment = href.split("#", 1)
            else:
                target_part, fragment = href, ""

            resolved = md.resolve() if not target_part else (md.parent / target_part).resolve()
            if not resolved.is_relative_to(REPO_ROOT):
                errors.append(f"Link escapes repository root in {md.relative_to(REPO_ROOT)}: {href}")
                continue
            if not resolved.exists():
                errors.append(f"Broken link in {md.relative_to(REPO_ROOT)}: {href}")
                continue

            if fragment and resolved.suffix.lower() == ".md":
                anchors = anchor_cache.get(resolved)
                if anchors is None:
                    anchors = extract_anchors(resolved.read_text(encoding="utf-8"))
                    anchor_cache[resolved] = anchors
                if fragment.lower() not in anchors:
                    errors.append(
                        f"Broken anchor in {md.relative_to(REPO_ROOT)}: {href}"
                    )

            try:
                rel = resolved.relative_to(SKILL_ROOT).as_posix()
                referenced_in_skill.add(rel)
            except ValueError:
                pass

    all_skill_files = {
        p.relative_to(SKILL_ROOT).as_posix()
        for p in SKILL_ROOT.rglob("*")
        if p.is_file() and "__pycache__" not in p.parts
    }
    allowed_unlinked = {"SKILL.md", "references/cases/index.md"}
    unreferenced = sorted(all_skill_files - referenced_in_skill - allowed_unlinked)
    for u in unreferenced:
        errors.append(f"Unreferenced file inside skill: {u}")

    if mode == "public":
        for forbidden in sorted(PRIVATE_ONLY_FILES_FORBIDDEN_IN_PUBLIC):
            if forbidden in all_skill_files:
                errors.append(f"Private-only file present in public repo: {forbidden}")

    # Verify image headers & licensing/registry completeness
    skill_imgs = sorted(
        p
        for p in (SKILL_ROOT / "assets").rglob("*")
        if p.is_file() and p.suffix.lower() in IMAGE_EXTS
    )
    for img in skill_imgs:
        check_image_magic(img, errors)

    if mode == "public":
        assets_license = REPO_ROOT / "ASSETS_LICENSE.md"
        if not assets_license.exists():
            errors.append("Missing ASSETS_LICENSE.md")
        else:
            lic_text = assets_license.read_text(encoding="utf-8")
            for img in skill_imgs:
                if img.name not in lic_text:
                    errors.append(f"Bundled public image not listed in ASSETS_LICENSE.md: {img.name}")
    else:
        reg_path = SKILL_ROOT / "references" / "asset-registry.json"
        if not reg_path.exists():
            errors.append("Missing private references/asset-registry.json")
        else:
            try:
                reg = json.loads(reg_path.read_text(encoding="utf-8"))
                assets_list = reg.get("assets", [])
                seen_paths: set[str] = set()
                for item in assets_list:
                    p = item.get("path")
                    if p in seen_paths:
                        errors.append(f"Duplicate path in asset-registry.json: {p}")
                    seen_paths.add(p)
                    for req in ("source", "rights", "quality"):
                        if not item.get(req):
                            errors.append(
                                f"asset-registry.json entry missing '{req}': {p}"
                            )
                    if bool(item.get("public_eligible")) != (item.get("rights") == "public-ok"):
                        errors.append(
                            f"asset-registry.json rights/public_eligible mismatch: {p}"
                        )
                actual_paths = {p.relative_to(SKILL_ROOT).as_posix() for p in skill_imgs}
                missing = sorted(actual_paths - seen_paths)
                extra = sorted(seen_paths - actual_paths)
                for p in missing:
                    errors.append(f"Private image missing from asset-registry.json: {p}")
                for p in extra:
                    errors.append(f"Stale entry in asset-registry.json: {p}")
                summary = reg.get("summary", {})
                expected_summary = {
                    "public_ok": sum(1 for e in assets_list if e.get("rights") == "public-ok"),
                    "private_only": sum(1 for e in assets_list if e.get("rights") == "private-only"),
                    "unverified": sum(1 for e in assets_list if e.get("rights") == "unverified"),
                    "low_res_screenshot": sum(1 for e in assets_list if e.get("quality") == "low-res-screenshot"),
                }
                if summary != expected_summary:
                    errors.append(
                        f"asset-registry.json summary mismatch: got {summary}, expected {expected_summary}"
                    )
            except (json.JSONDecodeError, KeyError, TypeError) as exc:
                errors.append(f"Invalid asset-registry.json: {exc}")

    return private_conv_links


def check_privacy_and_secrets(mode: str, errors: list[str]) -> None:
    patterns = FORBIDDEN_PATTERNS_PUBLIC if mode == "public" else FORBIDDEN_PATTERNS_PRIVATE
    text_exts = {".md", ".json", ".txt", ".yml", ".yaml", ".py", ".sh", ".ps1", ".toml", ".env"}
    for p in REPO_ROOT.rglob("*"):
        if not p.is_file() or ".git" in p.parts or "dist" in p.parts or "__pycache__" in p.parts:
            continue
        if p.name == "validate.py":
            continue
        if p.suffix.lower() not in text_exts:
            continue
        content = p.read_text(encoding="utf-8", errors="replace")
        for pat, desc in patterns:
            if re.search(pat, content):
                errors.append(f"Privacy/secret check failed ({desc}) in {p.relative_to(REPO_ROOT)}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate gpt-image-portrait-suite.")
    parser.add_argument(
        "--mode",
        choices=["public", "private"],
        default="public",
        help="Validation mode (default: public).",
    )
    args = parser.parse_args(argv)

    errors: list[str] = []
    manifest_version = check_manifests(args.mode, errors)
    check_frontmatter(args.mode, manifest_version, errors)
    private_conv_links = check_links_and_assets(args.mode, errors)
    check_privacy_and_secrets(args.mode, errors)

    if errors:
        print(f"VALIDATION FAILED [{args.mode}] ({len(errors)} issue(s)):")
        for e in errors:
            print(f"  - {e}")
        return 1

    skill_imgs = [
        p
        for p in (SKILL_ROOT / "assets").rglob("*")
        if p.is_file() and p.suffix.lower() in IMAGE_EXTS
    ]
    md_count = len([p for p in SKILL_ROOT.rglob("*.md")])
    manifest_count = len(PUBLIC_MANIFEST_PATHS if args.mode == "public" else PRIVATE_MANIFEST_PATHS)
    extra = f", {private_conv_links} private-conv links allowed" if args.mode == "private" else ""
    print(
        f"VALIDATION PASSED [{args.mode} v{manifest_version}]: "
        f"{manifest_count} manifests, {md_count} skill markdown files, "
        f"{len(skill_imgs)} bundled images, 0 broken links/anchors, 0 privacy leaks{extra}."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
