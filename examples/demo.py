"""Validate the release and install it into a temporary OpenCode project."""

import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "adaptive-multi-agent-v3.2-omo.zip"
SKILL_FILE = "adaptive-multi-agent/SKILL.md"


def main():
    subprocess.run([sys.executable, str(ROOT / "scripts/validate_package.py")], check=True)
    with TemporaryDirectory(prefix="adaptive-multi-agent-demo-") as folder:
        project = Path(folder)
        subprocess.run(
            [sys.executable, str(ROOT / "scripts/install_skill.py"), "--project", str(project)],
            check=True,
        )
        installed = project / ".opencode/skills" / SKILL_FILE
        with ZipFile(ARCHIVE) as archive:
            if installed.read_bytes() != archive.read(SKILL_FILE):
                sys.exit("Demo failed: installed SKILL.md differs from the release ZIP.")
        print("OK: project-local SKILL.md matches the release ZIP byte for byte.")


if __name__ == "__main__":
    main()
