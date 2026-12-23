from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import install_arep


class InstallerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.source = self.root / "source"
        (self.source / "references").mkdir(parents=True)
        (self.source / "SKILL.md").write_text(
            "---\nname: adaptive-research-execution\nmetadata:\n  version: \"0.10.0\"\n---\n",
            encoding="utf-8",
        )
        (self.source / "README.md").write_text("AREP test\n", encoding="utf-8")
        (self.source / "LICENSE").write_text("Apache License\nVersion 2.0\n", encoding="utf-8")
        (self.source / "NOTICE").write_text("Copyright notice\n", encoding="utf-8")
        (self.source / "DISCLAIMER.md").write_text("Reliance disclaimer\n", encoding="utf-8")
        (self.source / "RESPONSIBLE_USE.md").write_text("Responsible-use guidance\n", encoding="utf-8")
        (self.source / "references" / "guide.md").write_text("guide\n", encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def make_bundle(self, path: Path) -> None:
        files = [
            self.source / "SKILL.md",
            self.source / "README.md",
            self.source / "LICENSE",
            self.source / "NOTICE",
            self.source / "DISCLAIMER.md",
            self.source / "RESPONSIBLE_USE.md",
            self.source / "references" / "guide.md",
        ]
        entries = []
        with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            for file in files:
                rel = file.relative_to(self.source).as_posix()
                data = file.read_bytes()
                entries.append({
                    "path": rel,
                    "size": len(data),
                    "sha256": hashlib.sha256(data).hexdigest(),
                })
                zf.writestr(f"{install_arep.SKILL_NAME}/{rel}", data)
            manifest = {
                "schema_version": 1,
                "skill_name": install_arep.SKILL_NAME,
                "version": "0.10.0",
                "files": entries,
            }
            zf.writestr(
                f"{install_arep.SKILL_NAME}/{install_arep.MANIFEST_NAME}",
                json.dumps(manifest),
            )

    def test_install_from_directory(self):
        destination, version, backup = install_arep.install(self.source, self.root / "skills")
        self.assertEqual(version, "0.10.0")
        self.assertIsNone(backup)
        self.assertTrue((destination / "SKILL.md").is_file())
        self.assertTrue((destination / "references" / "guide.md").is_file())
        self.assertTrue((destination / "LICENSE").is_file())
        self.assertTrue((destination / "DISCLAIMER.md").is_file())
        self.assertTrue((destination / "RESPONSIBLE_USE.md").is_file())

    def test_install_verified_bundle(self):
        archive = self.root / "arep.zip"
        self.make_bundle(archive)
        destination, version, _ = install_arep.install(archive, self.root / "skills")
        self.assertEqual(version, "0.10.0")
        self.assertEqual(
            (destination / "README.md").read_text(encoding="utf-8"),
            "AREP test\n",
        )
        self.assertTrue((destination / "LICENSE").is_file())
        self.assertTrue((destination / "DISCLAIMER.md").is_file())

    def test_checksum_mismatch_is_rejected(self):
        archive = self.root / "arep.zip"
        tampered = self.root / "tampered.zip"
        self.make_bundle(archive)
        with zipfile.ZipFile(archive, "r") as original, zipfile.ZipFile(
            tampered, "w", compression=zipfile.ZIP_DEFLATED
        ) as changed:
            for info in original.infolist():
                data = original.read(info.filename)
                if info.filename == f"{install_arep.SKILL_NAME}/README.md":
                    data = b"tampered\n"
                changed.writestr(info.filename, data)
        with self.assertRaisesRegex(install_arep.InstallError, "Checksum/size verification failed"):
            install_arep.install(tampered, self.root / "skills")

    def test_missing_required_legal_notice_is_rejected(self):
        (self.source / "DISCLAIMER.md").unlink()
        with self.assertRaisesRegex(install_arep.InstallError, "missing a required legal/safety notice"):
            install_arep.install(self.source, self.root / "skills")

    def test_zip_slip_is_rejected(self):
        archive = self.root / "unsafe.zip"
        with zipfile.ZipFile(archive, "w") as zf:
            zf.writestr("../outside.txt", "bad")
        with self.assertRaises(install_arep.InstallError):
            install_arep.install(archive, self.root / "skills")

    def test_existing_installation_not_overwritten_by_default(self):
        target = self.root / "skills"
        existing = target / install_arep.SKILL_NAME
        existing.mkdir(parents=True)
        (existing / "user.txt").write_text("keep", encoding="utf-8")
        with self.assertRaises(install_arep.InstallError):
            install_arep.install(self.source, target)
        self.assertEqual((existing / "user.txt").read_text(encoding="utf-8"), "keep")

    def test_force_replacement_keeps_backup(self):
        target = self.root / "skills"
        existing = target / install_arep.SKILL_NAME
        existing.mkdir(parents=True)
        (existing / "user.txt").write_text("old", encoding="utf-8")
        destination, _, backup = install_arep.install(self.source, target, force=True)
        self.assertIsNotNone(backup)
        self.assertTrue((backup / "user.txt").is_file())
        self.assertFalse((destination / "user.txt").exists())


if __name__ == "__main__":
    unittest.main()
