#!/usr/bin/env python3
"""Build a portable, checksum-verified ZIP bundle of the AREP Agent Skill."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = "adaptive-research-execution"
RUNTIME_FILES = ("SKILL.md", "README.md", "LICENSE", "NOTICE", "DISCLAIMER.md", "RESPONSIBLE_USE.md")
RUNTIME_DIRS = ("references", "prompts", "templates", "schemas", "examples")
MANIFEST_NAME = "arep-manifest.json"


def version_from_skill() -> str:
    text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    match = re.search(r'^\s*version:\s*["\']?([0-9]+(?:\.[0-9]+){1,3})', text, re.M)
    if not match:
        raise SystemExit("Could not determine AREP version from SKILL.md metadata.")
    return match.group(1)


def collect_files() -> list[Path]:
    result: list[Path] = []
    for name in RUNTIME_FILES:
        path = ROOT / name
        if path.is_file():
            result.append(path)
    for dirname in RUNTIME_DIRS:
        base = ROOT / dirname
        if not base.exists():
            continue
        if base.is_symlink() or not base.is_dir():
            raise SystemExit(f"Runtime path must be a regular directory: {base}")
        for path in sorted(base.rglob("*")):
            if path.is_symlink():
                raise SystemExit(f"Refusing to package a symlink: {path}")
            if path.is_file():
                result.append(path)
    if not (ROOT / "SKILL.md").is_file():
        raise SystemExit("Repository root is missing SKILL.md")
    return sorted(result, key=lambda p: p.relative_to(ROOT).as_posix())


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path, default=None,
        help="Output ZIP path (default: dist/adaptive-research-execution-v<version>.zip)",
    )
    args = parser.parse_args()
    version = version_from_skill()
    files = collect_files()
    manifest_entries = []
    payloads: list[tuple[str, bytes]] = []
    for path in files:
        rel = path.relative_to(ROOT).as_posix()
        data = path.read_bytes()
        manifest_entries.append({
            "path": rel,
            "size": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
        })
        payloads.append((rel, data))
    manifest = {
        "schema_version": 1,
        "skill_name": SKILL_NAME,
        "version": version,
        "files": manifest_entries,
    }
    manifest_bytes = (json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode("utf-8")

    output = args.output or (ROOT / "dist" / f"{SKILL_NAME}-v{version}.zip")
    output = output.expanduser().resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for rel, data in payloads:
            zf.writestr(f"{SKILL_NAME}/{rel}", data)
        zf.writestr(f"{SKILL_NAME}/{MANIFEST_NAME}", manifest_bytes)
    with zipfile.ZipFile(output, "r") as zf:
        bad = zf.testzip()
        if bad:
            raise SystemExit(f"ZIP CRC verification failed for {bad}")
    print(f"Created {output}")
    print(f"Version: {version}; files: {len(payloads)}; archive bytes: {output.stat().st_size}")
    print(f"SHA-256: {hashlib.sha256(output.read_bytes()).hexdigest()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
