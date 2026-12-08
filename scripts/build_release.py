#!/usr/bin/env python3
"""Build deterministic, reproducible ChatGPT (.zip) and Codex (.tar.gz) release archives."""

from __future__ import annotations

import argparse
import gzip
import hashlib
import io
import json
import pathlib
import subprocess
import sys
import tarfile
import tempfile
import zipfile

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST_DIR = REPO_ROOT / "dist"

PUBLIC_INCLUDE = [
    "plugin.json",
    ".codex-plugin",
    "skills",
    "LICENSE",
    "ASSETS_LICENSE.md",
]

PRIVATE_INCLUDE = [
    "plugin.json",
    ".codex-plugin",
    "skills",
]

TEXT_EXTS = {".md", ".json", ".txt", ".py", ".yml", ".yaml"}
TEXT_NAMES = {"LICENSE"}

FIXED_MTIME = 1767225600  # 2026-01-01T00:00:00Z
FIXED_ZIP_DATE = (2026, 1, 1, 0, 0, 0)


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def read_normalized_bytes(path: pathlib.Path) -> bytes:
    raw = path.read_bytes()
    if path.suffix.lower() in TEXT_EXTS or path.name in TEXT_NAMES:
        raw = raw.replace(b"\r\n", b"\n").replace(b"\r", b"\n")
    return raw


def iter_release_files(mode: str) -> list[tuple[pathlib.Path, str]]:
    include = PUBLIC_INCLUDE if mode == "public" else PRIVATE_INCLUDE
    files: list[tuple[pathlib.Path, str]] = []
    for item in include:
        path = REPO_ROOT / item
        if path.is_file():
            files.append((path, item))
        elif path.is_dir():
            for child in sorted(path.rglob("*"), key=lambda p: p.relative_to(REPO_ROOT).as_posix()):
                if child.is_file() and "__pycache__" not in child.parts:
                    files.append((child, child.relative_to(REPO_ROOT).as_posix()))
        else:
            raise FileNotFoundError(f"Required release path missing: {path}")
    files.sort(key=lambda pair: pair[1])
    return files


def build_archives(mode: str, out_dir: pathlib.Path) -> tuple[pathlib.Path, pathlib.Path, int]:
    manifest = json.loads((REPO_ROOT / "plugin.json").read_text(encoding="utf-8"))
    name = manifest["name"]
    version = manifest["version"]
    out_dir.mkdir(parents=True, exist_ok=True)

    files = iter_release_files(mode)
    suffix = "" if mode == "public" else "-private"

    zip_path = out_dir / f"{name}{suffix}-v{version}.zip"
    with zipfile.ZipFile(
        zip_path,
        "w",
        compression=zipfile.ZIP_DEFLATED,
        compresslevel=6,
    ) as zf:
        for src, arcname in files:
            data = read_normalized_bytes(src)
            info = zipfile.ZipInfo(filename=arcname, date_time=FIXED_ZIP_DATE)
            info.compress_type = zipfile.ZIP_DEFLATED
            perm = 0o755 if src.suffix.lower() == ".py" else 0o644
            info.external_attr = (0o100000 | perm) << 16
            zf.writestr(info, data)

    tgz_path = out_dir / f"{name}{suffix}-v{version}.tar.gz"
    with tgz_path.open("wb") as raw_f:
        with gzip.GzipFile(filename="", mode="wb", fileobj=raw_f, mtime=FIXED_MTIME) as gz_f:
            with tarfile.open(fileobj=gz_f, mode="w", format=tarfile.PAX_FORMAT) as tf:
                for src, arcname in files:
                    data = read_normalized_bytes(src)
                    ti = tarfile.TarInfo(name=arcname)
                    ti.size = len(data)
                    ti.mtime = FIXED_MTIME
                    ti.mode = 0o755 if src.suffix.lower() == ".py" else 0o644
                    ti.uid = 0
                    ti.gid = 0
                    ti.uname = ""
                    ti.gname = ""
                    tf.addfile(ti, io.BytesIO(data))

    return zip_path, tgz_path, len(files)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build reproducible release archives.")
    parser.add_argument(
        "--mode",
        choices=["public", "private"],
        default="public",
        help="Build mode (default: public).",
    )
    parser.add_argument(
        "--skip-validate",
        action="store_true",
        help="Skip running validate.py before building.",
    )
    parser.add_argument(
        "--check-reproducible",
        action="store_true",
        help="Build twice in temp dirs and verify identical SHA-256 hashes.",
    )
    args = parser.parse_args(argv)

    if not args.skip_validate:
        val_script = REPO_ROOT / "scripts" / "validate.py"
        res = subprocess.run([sys.executable, str(val_script), "--mode", args.mode], check=False)
        if res.returncode != 0:
            print("Aborting build: validation failed.", file=sys.stderr)
            return res.returncode

    zip_path, tgz_path, count = build_archives(args.mode, DIST_DIR)
    zip_sha = sha256_file(zip_path)
    tgz_sha = sha256_file(tgz_path)

    sums_path = DIST_DIR / "SHA256SUMS.txt"
    sums_path.write_text(
        f"{zip_sha}  {zip_path.name}\n{tgz_sha}  {tgz_path.name}\n",
        encoding="utf-8",
        newline="\n",
    )

    print(f"Built {zip_path.name} ({zip_path.stat().st_size:,} bytes, {count} files, SHA-256 {zip_sha})")
    print(f"Built {tgz_path.name} ({tgz_path.stat().st_size:,} bytes, {count} files, SHA-256 {tgz_sha})")

    if args.check_reproducible:
        with tempfile.TemporaryDirectory() as tmp:
            z2, t2, _ = build_archives(args.mode, pathlib.Path(tmp))
            z2_sha = sha256_file(z2)
            t2_sha = sha256_file(t2)
            if z2_sha != zip_sha or t2_sha != tgz_sha:
                print("ERROR: Reproducibility check FAILED (hashes differ across builds).", file=sys.stderr)
                return 1
        print("Reproducibility check PASSED: identical SHA-256 across independent builds.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
