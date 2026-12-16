"""Diagnose an installed AMA skill without modifying host configuration."""

import argparse
import json
import re
import shutil
import subprocess
from pathlib import Path

from install_skill import SKILL, skills_directory
from validate_policy import validate


def diagnose(project=None):
    target = skills_directory(project) / SKILL
    checks = {}
    exe = shutil.which("opencode.cmd") or shutil.which("opencode")
    version = None
    if exe:
        try:
            result = subprocess.run([exe, "--version"], capture_output=True, text=True, timeout=10)
            version = result.stdout.strip() if result.returncode == 0 else "version check failed"
        except (OSError, subprocess.TimeoutExpired):
            version = "version check failed"
    checks["opencode"] = {"available": bool(exe), "version": version}
    entry = target / "SKILL.md"
    checks["skill_installed"] = entry.is_file()
    checks["missing_references"] = []
    checks["policy_valid"] = False
    try:
        validate(json.loads((target / "policy.json").read_text(encoding="utf-8")))
        checks["policy_valid"] = True
    except (OSError, ValueError, TypeError, KeyError) as error:
        checks["policy_error"] = str(error)
    required = ["references/operations.md", "references/adaptive-reasoning.md", "templates/state/STATE.md"]
    checks["missing_references"] = [p for p in required if not (target / p).is_file()]
    if entry.is_file():
        checks["module_count"] = len(re.findall(r"^## \d+\. ", entry.read_text(encoding="utf-8"), re.M))
    checks["possible_duplicate_global_skill"] = bool(project and (skills_directory(None) / SKILL).exists())
    checks["runtime_capabilities"] = "Not probed: subagents, providers and effort controls require host discovery."
    checks["configuration"] = "User configuration was not read or modified."
    return checks


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path)
    parser.add_argument("--require-opencode", action="store_true")
    args = parser.parse_args()
    report = diagnose(args.project)
    print(json.dumps(report, indent=2))
    raise SystemExit(int(not report["skill_installed"] or not report["policy_valid"]
                         or bool(report["missing_references"]) or report.get("module_count") != 35
                         or (args.require_opencode and not report["opencode"]["available"])))
