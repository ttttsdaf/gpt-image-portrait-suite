#!/usr/bin/env python3
"""Build clean ChatGPT (.zip) and Codex-compatible (.tar.gz) release archives."""

from __future__ import annotations

import json
import pathlib
import tarfile
import zipfile

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST_DIR = REPO_ROOT / "dist"

INCLUDE_TOP_LEVEL = [
    "plugin.json",
    ".codex-plugin",
    "skills",
    "LICENSE",
    "ASSETS_LICENSE.md",
]


def iter_release_files() -> list[tuple[pathlib.Path, str]]:
    files: list[tuple[pathlib.Path, str]] = []
    for item in INCLUDE_TOP_LEVEL:
        path = REPO_ROOT / item
        if path.is_file():
            files.append((path, item))
        elif path.is_dir():
            for child in sorted(path.rglob("*")):
                if child.is_file() and "__pycache__" not in child.parts:
                    files.append((child, child.relative_to(REPO_ROOT).as_posix()))
    return files


def main() -> None:
    manifest = json.loads((REPO_ROOT / "plugin.json").read_text(encoding="utf-8"))
    name = manifest["name"]
    version = manifest["version"]
    DIST_DIR.mkdir(parents=True, exist_ok=True)

    files = iter_release_files()

    zip_path = DIST_DIR / f"{name}-v{version}.zip"
    with zipfile.ZipFile(
        zip_path,
        "w",
        compression=zipfile.ZIP_DEFLATED,
        compresslevel=6,
        strict_timestamps=False,
    ) as zf:
        for src, arcname in files:
            zf.write(src, arcname)

    tgz_path = DIST_DIR / f"{name}-v{version}.tar.gz"
    with tarfile.open(tgz_path, "w:gz") as tf:
        for src, arcname in files:
            tf.add(src, arcname=arcname)

    print(f"Built {zip_path.name} ({zip_path.stat().st_size:,} bytes, {len(files)} files)")
    print(f"Built {tgz_path.name} ({tgz_path.stat().st_size:,} bytes, {len(files)} files)")


if __name__ == "__main__":
    main()
