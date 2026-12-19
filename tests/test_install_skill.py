"""Exercise the offline installer through its CLI."""

import os
import stat
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
INSTALLER = ROOT / "scripts" / "install_skill.py"
SKILL = "adaptive-multi-agent"
ENTRYPOINT = f"{SKILL}/SKILL.md"
SKILL_CONTENT = b"---\nname: adaptive-multi-agent\ndescription: Test skill\n---\n"


class InstallSkillTests(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory(prefix="test-install-skill-")
        self.addCleanup(temporary.cleanup)
        self.directory = Path(temporary.name)
        self.project = self.directory / "project"
        self.project.mkdir()
        self.skills = self.project / ".opencode" / "skills"
        self.destination = self.skills / SKILL

    def run_installer(self, *arguments, env=None):
        return subprocess.run(
            [sys.executable, "-B", str(INSTALLER), *map(str, arguments)],
            cwd=self.directory,
            env=env,
            capture_output=True,
            text=True,
            timeout=30,
        )

    def write_archive(self, *entries):
        path = self.directory / "test.zip"
        with ZipFile(path, "w") as archive:
            for name, data in entries:
                archive.writestr(name, data)
        return path

    def assert_rejected(self, archive, message):
        result = self.run_installer("--project", self.project, "--archive", archive)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(message, result.stderr)
        self.assertFalse(self.destination.exists())
        if self.skills.exists():
            self.assertEqual(list(self.skills.iterdir()), [])

    def test_installs_packaged_zip_into_project_from_another_directory(self):
        result = self.run_installer("--project", self.project)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(list(self.skills.iterdir()), [self.destination])
        with ZipFile(ROOT / f"{SKILL}-v3.2-omo.zip") as archive:
            expected = {
                entry.filename: archive.read(entry)
                for entry in archive.infolist()
                if not entry.is_dir()
            }
        installed = {
            path.relative_to(self.skills).as_posix(): path.read_bytes()
            for path in self.destination.rglob("*")
            if path.is_file()
        }
        self.assertEqual(installed, expected)

    def test_installs_override_zip_into_xdg_or_home_config(self):
        archive = self.write_archive(
            (f"{SKILL}/", b""),
            (ENTRYPOINT, SKILL_CONTENT),
            (f"{SKILL}/references/example.md", b"Example\n"),
        )
        home = self.directory / "home"
        xdg = self.directory / "custom config"
        env = dict(os.environ, HOME=str(home), USERPROFILE=str(home))
        env.pop("XDG_CONFIG_HOME", None)
        for xdg_home in (None, xdg):
            with self.subTest(xdg_home=xdg_home):
                if xdg_home is not None:
                    env["XDG_CONFIG_HOME"] = str(xdg_home)
                result = self.run_installer("--archive", archive, env=env)
                self.assertEqual(result.returncode, 0, result.stderr)
                config = xdg_home if xdg_home is not None else home / ".config"
                installed = config / "opencode" / "skills" / SKILL
                self.assertEqual((installed / "SKILL.md").read_bytes(), SKILL_CONTENT)
                self.assertEqual((installed / "references" / "example.md").read_bytes(), b"Example\n")

    def test_refuses_existing_skill_and_preserves_its_files(self):
        self.destination.mkdir(parents=True)
        skill_file = self.destination / "SKILL.md"
        skill_file.write_bytes(b"Local changes\n")

        result = self.run_installer("--project", self.project)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Destination already exists", result.stderr)
        self.assertEqual(skill_file.read_bytes(), b"Local changes\n")
        self.assertEqual(list(self.destination.iterdir()), [skill_file])
        self.assertEqual(list(self.skills.iterdir()), [self.destination])

    def test_rejects_nonexistent_project(self):
        missing = self.directory / "missing"
        result = self.run_installer("--project", missing)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Project must be an existing directory", result.stderr)
        self.assertFalse(missing.exists())

    def test_rejects_invalid_zip_and_zip_without_entrypoint(self):
        path = self.directory / "invalid.zip"
        path.write_bytes(b"This is not a ZIP file.")
        self.assert_rejected(path, "not a zip file")
        archive = self.write_archive((f"{SKILL}/README.md", b"Missing entrypoint\n"))
        self.assert_rejected(archive, f"ZIP is missing {ENTRYPOINT}")

    def test_removes_staging_after_a_corrupt_member(self):
        data = b"unique payload to corrupt"
        archive = self.write_archive((ENTRYPOINT, SKILL_CONTENT), (f"{SKILL}/extra.md", data))
        archive.write_bytes(archive.read_bytes().replace(data, b"X" + data[1:], 1))
        self.assert_rejected(archive, "Bad CRC-32")

    def test_rejects_unsafe_paths_and_symlinks(self):
        link = ZipInfo(f"{SKILL}/link")
        link.create_system = 3
        link.external_attr = (stat.S_IFLNK | 0o777) << 16
        # Keep the backslash even when writing the fixture on Windows.
        backslash = ZipInfo()
        backslash.filename = f"{SKILL}\\..\\escape.md"
        for member, message in (
            (f"{SKILL}/../escape.md", "Unsafe or unexpected path"),
            ("/escape.md", "Unsafe or unexpected path"),
            ("outside/extra.md", "Unsafe or unexpected path"),
            (f"{SKILL}/SKILL.md:stream", "Unsafe or unexpected path"),
            (f"{SKILL}/NUL.md", "Unsafe or unexpected path"),
            (backslash, "Unsafe or unexpected path"),
            (link, "Unsupported file type"),
        ):
            with self.subTest(member=member):
                archive = self.write_archive((ENTRYPOINT, SKILL_CONTENT), (member, b"../escape.md"))
                self.assert_rejected(archive, message)

    def test_rejects_duplicate_files_and_case_aliases(self):
        with self.assertWarnsRegex(UserWarning, "Duplicate name"):
            duplicate = self.write_archive((ENTRYPOINT, SKILL_CONTENT), (ENTRYPOINT, b"Duplicate"))
        self.assert_rejected(duplicate, "Duplicate path")
        alias = self.write_archive((ENTRYPOINT, SKILL_CONTENT), (f"{SKILL}/skill.md", b"Alias"))
        self.assert_rejected(alias, "Duplicate path")


if __name__ == "__main__":
    unittest.main()
