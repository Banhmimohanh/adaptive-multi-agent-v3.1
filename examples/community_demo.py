"""Real disposable V3.1.1 installation and local runtime trace; no LLM calls."""

import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
from build_release import build
from install_skill import maintain
from doctor import diagnose
from runtime import start, resume, status


def main():
    with TemporaryDirectory(prefix="ama-community-demo-") as folder:
        project = Path(folder)
        archive, checksum = build(project / "skill.zip")
        maintain(project, archive)
        doctor = diagnose(project)
        assert doctor["skill_installed"] and doctor["policy_valid"]
        assert doctor["module_count"] == 35 and not doctor["missing_references"]
        plan = json.loads((ROOT / "examples/runtime-plan.json").read_text())
        state = project / "demo.db"
        result = start(plan, state)
        assert result["status"] == "completed" and result["spent"] == 6
        assert resume(state) == status(state)
        print(json.dumps({"type": "real-offline-execution", "skill_sha256": checksum,
                          "installed_modules": doctor["module_count"], "policy_valid": True,
                          "opencode": doctor["opencode"], "local_runtime_status": result["status"],
                          "local_credits_spent": result["spent"], "attempts": len(result["attempts"]),
                          "resume_idempotent": True, "model_calls": 0}, indent=2))


if __name__ == "__main__":
    main()
