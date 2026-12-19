"""Verify the OpenCode skill source and the published ZIP."""

import json
import re
import sys
from pathlib import Path
from zipfile import BadZipFile, ZipFile


ROOT = Path(__file__).resolve().parents[1]
SKILL = "adaptive-multi-agent"
ARCHIVE = ROOT / f"{SKILL}-v3.2-omo.zip"
REQUIRED = {
    "SKILL.md",
    "README.md",
    "CHANGELOG.md",
    "policy.json",
    "references/adaptive-reasoning.md",
    "references/operations.md",
    "references/omo-integration.md",
    "templates/task-contract.md",
    "templates/worker-report.md",
}


def normalize_text(data, name):
    if name.endswith((".md", ".json")):
        return data.replace(b"\r\n", b"\n").replace(b"\r", b"\n")
    return data


def read_archive():
    files = {}
    seen = set()
    with ZipFile(ARCHIVE) as archive:
        for entry in archive.infolist():
            name = entry.filename
            parts = name.removesuffix("/").split("/")
            if (
                parts[0] != SKILL
                or any(part in {"", ".", ".."} for part in parts)
                or "\\" in name
                or (len(parts) < 2 and not entry.is_dir())
            ):
                raise ValueError(f"Unexpected path in ZIP: {name!r}")
            if name in seen:
                raise ValueError(f"Duplicate path in ZIP: {name!r}")
            seen.add(name)
            if not entry.is_dir():
                relative = "/".join(parts[1:])
                files[relative] = normalize_text(archive.read(entry), relative)
    return files


def validate():
    skill_dir = ROOT / SKILL
    source = {}
    for path in sorted(skill_dir.rglob("*")):
        if path.is_file():
            relative = path.relative_to(skill_dir).as_posix()
            source[relative] = normalize_text(path.read_bytes(), relative)

    missing = REQUIRED - source.keys()
    if missing:
        raise ValueError(f"Missing skill files: {', '.join(sorted(missing))}")

    frontmatter = re.match(rb"\A---\n(.*?)\n---(?:\n|\Z)", source["SKILL.md"], re.S)
    if not frontmatter:
        raise ValueError("SKILL.md must start with YAML frontmatter.")
    header = frontmatter.group(1)
    if not re.search(rb"^name:[ \t]*adaptive-multi-agent[ \t]*$", header, re.M):
        raise ValueError(f"SKILL.md must declare name: {SKILL}.")
    if not re.search(rb"^description:[ \t]*\S", header, re.M):
        raise ValueError("SKILL.md must declare a nonempty description.")

    for name, contents in source.items():
        if name.endswith(".json"):
            try:
                json.loads(contents)
            except (json.JSONDecodeError, UnicodeDecodeError) as exc:
                raise ValueError(f"Invalid JSON: {name}") from exc

    archive = read_archive()
    missing_from_zip = source.keys() - archive.keys()
    extra_in_zip = archive.keys() - source.keys()
    if missing_from_zip or extra_in_zip:
        raise ValueError(
            f"ZIP file list differs: missing {sorted(missing_from_zip)}; "
            f"extra {sorted(extra_in_zip)}."
        )
    changed = [name for name, contents in source.items() if contents != archive[name]]
    if changed:
        raise ValueError(f"ZIP content differs for: {', '.join(changed)}")

    print(f"OK: {len(source)} skill files match {ARCHIVE.name}; frontmatter and JSON checked.")


if __name__ == "__main__":
    try:
        validate()
    except (BadZipFile, OSError, RuntimeError, ValueError) as exc:
        sys.exit(f"Package validation failed: {exc}")
