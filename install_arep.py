#!/usr/bin/env python3
"""Install the AREP Agent Skill from a checkout or a verified AREP bundle.

Uses only the Python standard library. Existing installations are never
replaced unless --force is supplied; forced replacements keep a timestamped
backup beside the new installation.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import sys
import tempfile
import zipfile

SKILL_NAME = "adaptive-research-execution"
RUNTIME_FILES = ("SKILL.md", "README.md", "LICENSE", "NOTICE", "DISCLAIMER.md", "RESPONSIBLE_USE.md")
RUNTIME_DIRS = ("references", "prompts", "templates", "schemas", "examples")
MANIFEST_NAME = "arep-manifest.json"
MAX_ARCHIVE_BYTES = 100 * 1024 * 1024
MAX_ARCHIVE_FILES = 10_000


class InstallError(Exception):
    """Raised for invalid or unsafe installation sources."""


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def skill_version(skill_md: str) -> str:
    match = re.search(r'^\s*version:\s*["\']?([0-9]+(?:\.[0-9]+){1,3})', skill_md, re.M)
    return match.group(1) if match else "unknown"


def validate_skill_root(root: Path) -> str:
    skill_file = root / "SKILL.md"
    if not skill_file.is_file() or skill_file.is_symlink():
        raise InstallError(f"Source is missing a regular SKILL.md: {root}")
    content = skill_file.read_text(encoding="utf-8")
    if not re.search(r"^name:\s*" + re.escape(SKILL_NAME) + r"\s*$", content, re.M):
        raise InstallError(f"SKILL.md must declare name: {SKILL_NAME}")
    for required in ("LICENSE", "NOTICE", "DISCLAIMER.md", "RESPONSIBLE_USE.md"):
        required_path = root / required
        if not required_path.is_file() or required_path.is_symlink():
            raise InstallError(f"Skill package is missing a required legal/safety notice: {required}")
    license_text = (root / "LICENSE").read_text(encoding="utf-8")
    if "Apache License" not in license_text or "Version 2.0" not in license_text:
        raise InstallError("LICENSE must contain the Apache License, Version 2.0.")
    return skill_version(content)


def safe_relative_path(raw: str) -> PurePosixPath:
    # ZIP paths are POSIX paths regardless of the host operating system.
    path = PurePosixPath(raw)
    if not raw or path.is_absolute() or ".." in path.parts or "\\" in raw:
        raise InstallError(f"Unsafe archive path: {raw!r}")
    if path.parts and ":" in path.parts[0]:
        raise InstallError(f"Unsafe archive path: {raw!r}")
    return path


def source_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for name in RUNTIME_FILES:
        item = root / name
        if item.is_file() and not item.is_symlink():
            files.append(item)
    for directory in RUNTIME_DIRS:
        base = root / directory
        if not base.exists():
            continue
        if base.is_symlink() or not base.is_dir():
            raise InstallError(f"Runtime directory is not a regular directory: {base}")
        for item in sorted(base.rglob("*")):
            if item.is_symlink():
                raise InstallError(f"Symbolic links are not allowed in the skill source: {item}")
            if item.is_file():
                files.append(item)
    if not any(p.name == "SKILL.md" for p in files):
        raise InstallError(f"No SKILL.md found under {root}")
    return sorted(files, key=lambda p: p.relative_to(root).as_posix())


def load_archive(archive: Path, staging: Path) -> tuple[Path, str]:
    try:
        zf = zipfile.ZipFile(archive)
    except (OSError, zipfile.BadZipFile) as exc:
        raise InstallError(f"Cannot open ZIP archive: {exc}") from exc

    with zf:
        infos = zf.infolist()
        if len(infos) > MAX_ARCHIVE_FILES:
            raise InstallError(f"Archive contains too many entries ({len(infos)}).")
        total_size = sum(info.file_size for info in infos)
        if total_size > MAX_ARCHIVE_BYTES:
            raise InstallError("Archive exceeds the 100 MiB uncompressed size limit.")

        seen: set[str] = set()
        expected_prefix = SKILL_NAME + "/"
        for info in infos:
            rel = safe_relative_path(info.filename.rstrip("/"))
            if info.filename in seen:
                raise InstallError(f"Duplicate ZIP entry: {info.filename}")
            seen.add(info.filename)
            if not info.is_dir() and not info.filename.startswith(expected_prefix):
                raise InstallError("AREP bundle entries must be inside the adaptive-research-execution/ folder.")
            # Reject symlinks and other special file types from Unix ZIP metadata.
            mode = (info.external_attr >> 16) & 0xFFFF
            if mode and (mode & 0o170000) not in (0, 0o100000, 0o040000):
                raise InstallError(f"Special files are not allowed in the archive: {info.filename}")
            if info.is_dir():
                continue
            dest = staging.joinpath(*rel.parts)
            dest.parent.mkdir(parents=True, exist_ok=True)
            with zf.open(info, "r") as src, dest.open("wb") as dst:
                shutil.copyfileobj(src, dst)

    root = staging / SKILL_NAME
    version = validate_skill_root(root)
    manifest_path = root / MANIFEST_NAME
    if not manifest_path.is_file():
        raise InstallError(f"Bundle is missing {MANIFEST_NAME}; build it with scripts/package_arep.py.")
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise InstallError(f"Invalid {MANIFEST_NAME}: {exc}") from exc
    if not isinstance(manifest, dict):
        raise InstallError("AREP bundle manifest must be a JSON object.")
    if manifest.get("schema_version") != 1 or manifest.get("skill_name") != SKILL_NAME:
        raise InstallError("Unsupported or mismatched AREP bundle manifest.")
    if manifest.get("version") != version:
        raise InstallError("Bundle manifest version does not match SKILL.md metadata.")
    entries = manifest.get("files")
    if not isinstance(entries, list):
        raise InstallError("Bundle manifest 'files' must be an array.")

    listed: set[str] = set()
    for entry in entries:
        if not isinstance(entry, dict):
            raise InstallError("Each bundle manifest entry must be a JSON object.")
        rel = safe_relative_path(entry.get("path", ""))
        rel_text = rel.as_posix()
        if rel_text in listed or rel_text == MANIFEST_NAME:
            raise InstallError(f"Duplicate or invalid manifest path: {rel_text}")
        listed.add(rel_text)
        file_path = root.joinpath(*rel.parts)
        if not file_path.is_file() or file_path.is_symlink():
            raise InstallError(f"Manifest file is missing or not regular: {rel_text}")
        data = file_path.read_bytes()
        if len(data) != entry.get("size") or sha256_bytes(data) != entry.get("sha256"):
            raise InstallError(f"Checksum/size verification failed for {rel_text}")

    actual = {
        p.relative_to(root).as_posix()
        for p in root.rglob("*")
        if p.is_file() and p.name != MANIFEST_NAME
    }
    if listed != actual:
        missing = sorted(listed - actual)
        extra = sorted(actual - listed)
        raise InstallError(f"Manifest inventory mismatch. Missing={missing}; unlisted={extra}")
    return root, version


def copy_source_directory(source: Path, staging: Path) -> tuple[Path, str]:
    root = source.resolve()
    version = validate_skill_root(root)
    destination = staging / SKILL_NAME
    destination.mkdir(parents=True)
    for item in source_files(root):
        relative = item.relative_to(root)
        out = destination / relative
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(item, out)
    return destination, version


def install(source: Path, target_parent: Path, force: bool = False) -> tuple[Path, str, Path | None]:
    target_parent = target_parent.expanduser().resolve()
    target_parent.mkdir(parents=True, exist_ok=True)
    destination = target_parent / SKILL_NAME
    if destination.exists() and not force:
        raise InstallError(
            f"Installation already exists: {destination}. Use --force to replace it; a backup will be kept."
        )

    with tempfile.TemporaryDirectory(prefix="arep-install-", dir=target_parent) as tmp_name:
        temp_root = Path(tmp_name)
        if source.is_file() and source.suffix.lower() == ".zip":
            staged_root, version = load_archive(source, temp_root)
            staged_skill = staged_root
        elif source.is_dir():
            staged_skill, version = copy_source_directory(source, temp_root)
        else:
            raise InstallError(f"Source must be a repository directory or AREP bundle ZIP: {source}")

        final_stage = temp_root / "ready-to-install"
        os.replace(staged_skill, final_stage)
        backup: Path | None = None
        if destination.exists() or destination.is_symlink():
            stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
            backup = target_parent / f"{SKILL_NAME}.backup-{stamp}"
            suffix = 1
            while backup.exists():
                backup = target_parent / f"{SKILL_NAME}.backup-{stamp}-{suffix}"
                suffix += 1
            os.replace(destination, backup)
        try:
            os.replace(final_stage, destination)
        except Exception:
            if backup is not None and backup.exists() and not destination.exists():
                os.replace(backup, destination)
            raise
    return destination, version, backup


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--source", type=Path, default=Path(__file__).resolve().parent,
        help="AREP repository directory or verified AREP bundle ZIP (default: this script's directory)",
    )
    parser.add_argument(
        "--target", type=Path, default=Path.home() / ".agents" / "skills",
        help="Parent directory for installed skills (default: ~/.agents/skills)",
    )
    parser.add_argument(
        "--force", action="store_true",
        help="Replace an existing installation while keeping a timestamped backup",
    )
    args = parser.parse_args()
    try:
        destination, version, backup = install(args.source, args.target, args.force)
    except (InstallError, OSError) as exc:
        print(f"AREP installation failed: {exc}", file=sys.stderr)
        return 1
    print(f"Installed AREP {version} at: {destination}")
    if backup:
        print(f"Previous installation backed up at: {backup}")
    print("Restart or refresh your agent client so it can discover the skill.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
