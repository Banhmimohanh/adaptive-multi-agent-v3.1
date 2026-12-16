"""Build a deterministic Skill Edition ZIP; never publish it."""

import argparse
import hashlib
import os
from pathlib import Path
from tempfile import NamedTemporaryFile
from zipfile import ZIP_STORED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]


def build(output=None):
    version = (ROOT / "VERSION").read_text().strip()
    output = Path(output) if output else ROOT / "dist" / f"adaptive-multi-agent-v{version}.zip"
    output.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(prefix=".ama-build-", suffix=".zip", dir=output.parent, delete=False) as staged_file:
        staged = Path(staged_file.name)
    try:
        with ZipFile(staged, "w", compression=ZIP_STORED) as archive:
            for source in sorted((ROOT / "adaptive-multi-agent").rglob("*")):
                if source.is_symlink():
                    raise ValueError(f"Unexpected symlink: {source}")
                if not source.is_file():
                    continue
                if any(p.startswith(".") or p == "__pycache__" for p in source.relative_to(ROOT).parts):
                    raise ValueError(f"Unexpected source path: {source}")
                info = ZipInfo(source.relative_to(ROOT).as_posix(), (2026, 1, 1, 0, 0, 0))
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                data = source.read_bytes()
                if source.suffix in (".md", ".json"):
                    data = data.replace(b"\r\n", b"\n")
                archive.writestr(info, data)
        digest = hashlib.sha256(staged.read_bytes()).hexdigest()
        os.replace(staged, output)
        output.with_suffix(output.suffix + ".sha256").write_text(f"{digest}  {output.name}\n", encoding="utf-8")
    finally:
        staged.unlink(missing_ok=True)
    return output, digest


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    print(*build(args.output))
