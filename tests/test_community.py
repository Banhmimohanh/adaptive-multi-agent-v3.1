"""Compatibility, release reproducibility, policy and lifecycle regression checks."""

import copy
import hashlib
import importlib.util
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_release import build
from configure_policy import proposal
from install_skill import maintain
from validate_policy import DEFAULT, merge_missing, validate


class CommunityTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.folder = Path(self.temporary.name)
        self.policy = json.loads(DEFAULT.read_text(encoding="utf-8"))

    def test_original_35_modules_are_byte_identical(self):
        fixture = json.loads((ROOT / "tests/fixtures/v3.1.json").read_text(encoding="utf-8"))
        skill = (ROOT / "adaptive-multi-agent/SKILL.md").read_bytes().replace(b"\r\n", b"\n")
        self.assertEqual(hashlib.sha256(skill).hexdigest(), fixture["skill_sha256"])
        self.assertEqual(len(fixture["modules"]), 35)
        self.assertEqual([int(n) for n, title in fixture["modules"]], list(range(1, 36)))

    def test_all_original_policy_values_and_fields_preserved(self):
        fixture = json.loads((ROOT / "tests/fixtures/v3.1.json").read_text(encoding="utf-8"))
        self.assertEqual(self.policy, fixture["policy"])

    def test_invalid_policy_variants_fail(self):
        for key, value in [("max_concurrent_workers", 0), ("max_delegation_depth", True),
                           ("additional_paid_budget_usd", -1), ("context_checkpoint_percent", 101),
                           ("default_mode", "invented")]:
            bad = copy.deepcopy(self.policy)
            bad[key] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                validate(bad)
        bad = copy.deepcopy(self.policy)
        bad["adaptive_reasoning"]["score_weights"]["complexity"] = 31
        with self.assertRaises(ValueError):
            validate(bad)
        bad = copy.deepcopy(self.policy)
        bad["adaptive_reasoning"]["score_bands"][1]["min"] = 19
        with self.assertRaises(ValueError):
            validate(bad)

    def test_schema_defaults_profiles_and_schema_rejection(self):
        self.assertEqual(len(list((ROOT / "examples/profiles").glob("*.json"))), 9)
        for profile in (ROOT / "examples/profiles").glob("*.json"):
            validate(proposal(DEFAULT, profile))
        if importlib.util.find_spec("jsonschema"):
            import jsonschema
            schema = json.loads((ROOT / "schemas/policy.schema.json").read_text())
            jsonschema.Draft202012Validator.check_schema(schema)
            validator = jsonschema.Draft202012Validator(schema)
            validator.validate(self.policy)
            bad = copy.deepcopy(self.policy)
            bad["lock_main_agent_model"] = "yes"
            self.assertTrue(list(validator.iter_errors(bad)))

    def test_safe_migration_keeps_custom_values_and_extensions(self):
        original = {"max_concurrent_workers": 2, "custom_extension": {"keep": True}}
        merged = merge_missing(original, self.policy)
        validate(merged)
        self.assertEqual(merged["max_concurrent_workers"], 2)
        self.assertEqual(merged["custom_extension"], {"keep": True})
        self.assertEqual(len(original), 2)

    def test_release_rebuild_is_deterministic(self):
        first, digest = build(self.folder / "one.zip")
        second, other = build(self.folder / "two.zip")
        self.assertEqual(first.read_bytes(), second.read_bytes())
        self.assertEqual(digest, other)

    def test_lifecycle_dry_run_update_backup_uninstall(self):
        archive, _ = build(self.folder / "release.zip")
        project = self.folder / "project"
        project.mkdir()
        maintain(project, archive, dry_run=True)
        self.assertFalse((project / ".opencode").exists())
        maintain(project, archive)
        installed = project / ".opencode/skills/adaptive-multi-agent"
        custom = copy.deepcopy(self.policy)
        custom["max_concurrent_workers"] = 2
        (installed / "policy.json").write_text(json.dumps(custom))
        (installed / "custom-note.txt").write_text("preserved in backup")
        report = maintain(project, archive, "update")
        self.assertEqual(json.loads((installed / "policy.json").read_text())["max_concurrent_workers"], 2)
        self.assertTrue((Path(report["backup"]) / "custom-note.txt").is_file())
        result = maintain(project, archive, "uninstall")
        self.assertFalse(installed.exists())
        self.assertTrue((Path(result["backup"]) / "SKILL.md").is_file())

    def test_update_rolls_back_on_install_failure(self):
        archive, _ = build(self.folder / "release.zip")
        project = self.folder / "project"
        project.mkdir()
        maintain(project, archive)
        with patch("install_skill.install", side_effect=OSError("injected failure")):
            with self.assertRaises(OSError):
                maintain(project, archive, "update")
        self.assertTrue((project / ".opencode/skills/adaptive-multi-agent/SKILL.md").is_file())

    def test_update_preserves_concurrent_creator_and_backup(self):
        archive, _ = build(self.folder / "release.zip")
        project = self.folder / "project"
        project.mkdir()
        maintain(project, archive)
        destination = project / ".opencode/skills/adaptive-multi-agent"

        def concurrent_creator(*args):
            destination.mkdir()
            (destination / "unrelated.txt").write_text("keep this")
            raise FileExistsError("concurrent creator")

        with patch("install_skill.install", side_effect=concurrent_creator):
            with self.assertRaises(FileExistsError):
                maintain(project, archive, "update")
        self.assertEqual((destination / "unrelated.txt").read_text(), "keep this")
        backups = list(destination.parent.glob(".adaptive-multi-agent.backup-*"))
        self.assertEqual(len(backups), 1)
        self.assertTrue((backups[0] / "SKILL.md").is_file())

    def test_rollback_preserves_directory_replaced_after_install(self):
        archive, _ = build(self.folder / "release.zip")
        project = self.folder / "project"
        project.mkdir()
        maintain(project, archive)
        destination = project / ".opencode/skills/adaptive-multi-agent"

        def replace_during_merge(*args):
            destination.rename(destination.with_name("moved-new-install"))
            destination.mkdir()
            (destination / "unrelated.txt").write_text("keep this")
            raise ValueError("injected migration failure")

        with patch("validate_policy.merge_missing", side_effect=replace_during_merge):
            with self.assertRaises(ValueError):
                maintain(project, archive, "update")
        self.assertEqual((destination / "unrelated.txt").read_text(), "keep this")
        self.assertEqual(len(list(destination.parent.glob(".adaptive-multi-agent.backup-*"))), 1)

    def test_failed_build_preserves_prior_archive_and_checksum(self):
        output, _ = build(self.folder / "release.zip")
        previous = output.read_bytes()
        checksum = output.with_suffix(".zip.sha256").read_bytes()
        with patch("build_release.ZipFile", side_effect=OSError("injected build failure")):
            with self.assertRaises(OSError):
                build(output)
        self.assertEqual(output.read_bytes(), previous)
        self.assertEqual(output.with_suffix(".zip.sha256").read_bytes(), checksum)


if __name__ == "__main__":
    unittest.main()
