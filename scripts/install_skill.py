"""Install the packaged Adaptive Multi-Agent skill from a local ZIP."""

import argparse
import os
import shutil
import stat
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory
from unicodedata import normalize
from zipfile import ZipFile, ZipInfo


SKILL = "adaptive-multi-agent"
DEFAULT_ARCHIVE = Path(__file__).resolve().parents[1] / f"{SKILL}-v3.1.zip"
WINDOWS_DEVICES = {"CON", "PRN", "AUX", "NUL", "CONIN$", "CONOUT$"} | {
    f"{device}{digit}" for device in ("COM", "LPT") for digit in "123456789¹²³"
}


def unsafe_component(part: str) -> bool:
    return (
        not part
        or part.endswith((" ", "."))
        or any(ord(char) < 32 or char in '<>:"\\|?*' for char in part)
        or part.partition(".")[0].rstrip(" ").upper() in WINDOWS_DEVICES
    )


def archive_members(archive: ZipFile) -> dict[tuple[str, ...], ZipInfo]:
    members = {}
    seen = {}
    for entry in archive.infolist():
        # ZipInfo.filename can strip NULs and normalize Windows separators.
        name = entry.orig_filename
        top, *relative = name.removesuffix("/").split("/")
        directory = entry.is_dir()
        if top != SKILL or any(map(unsafe_component, relative)) or not (relative or directory):
            raise ValueError(f"Unsafe or unexpected path in ZIP: {name!r}")

        expected_type = stat.S_IFDIR if directory else stat.S_IFREG
        file_type = stat.S_IFMT(entry.external_attr >> 16)
        if file_type not in (0, expected_type) or entry.external_attr & stat.FILE_ATTRIBUTE_REPARSE_POINT:
            raise ValueError(f"Unsupported file type in ZIP: {name!r}")
        if directory and entry.file_size:
            raise ValueError(f"ZIP directory contains file data: {name!r}")

        path = tuple(relative)
        key = tuple(normalize("NFC", part).casefold() for part in path)
        if key in seen:
            raise ValueError(f"Duplicate path in ZIP: {name!r}")
        seen[key] = entry
        members[path] = entry

    if len(members) > 1000 or sum(entry.file_size for entry in members.values()) > 20 * 1024 * 1024:
        raise ValueError("ZIP exceeds the skill package size limit")

    skill_file = members.get(("SKILL.md",))
    if skill_file is None or skill_file.is_dir():
        raise ValueError(f"ZIP is missing {SKILL}/SKILL.md.")

    for path in seen:
        for depth in range(1, len(path)):
            ancestor = seen.get(path[:depth])
            if ancestor is not None and not ancestor.is_dir():
                raise ValueError(f"ZIP file is used as a directory: {ancestor.orig_filename!r}")
    return members


def skills_directory(project: Path | None) -> Path:
    if project is not None:
        project = project.expanduser()
        if not project.is_dir():
            raise ValueError(f"Project must be an existing directory: {project}")
        return project / ".opencode" / "skills"

    xdg_home = os.environ.get("XDG_CONFIG_HOME")
    config = Path(xdg_home).expanduser() if xdg_home else Path.home() / ".config"
    return config / "opencode" / "skills"


def require_absent(destination: Path) -> None:
    try:
        destination.lstat()
    except FileNotFoundError:
        return
    raise FileExistsError(f"Destination already exists: {destination}")


def publish(staged: Path, destination: Path) -> None:
    require_absent(destination)
    if os.name == "nt":
        staged.rename(destination)
        return

    # POSIX rename can replace an empty directory. Claim the path exclusively
    # so a directory created after the check cannot be overwritten.
    destination.mkdir()
    try:
        staged.rename(destination)
    except BaseException:
        destination.rmdir()
        raise


def install(project: Path | None, archive_path: Path) -> Path:
    parent = skills_directory(project).absolute()
    destination = parent / SKILL
    require_absent(destination)

    with ZipFile(archive_path.expanduser()) as archive:
        members = archive_members(archive)
        parent.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(prefix=f".{SKILL}-", dir=parent) as temporary:
            staged = Path(temporary) / SKILL
            staged.mkdir()
            for relative, entry in members.items():
                target = staged.joinpath(*relative)
                with archive.open(entry) as source:
                    if entry.is_dir():
                        source.read(1)
                        target.mkdir(parents=True, exist_ok=True)
                    else:
                        target.parent.mkdir(parents=True, exist_ok=True)
                        with target.open("xb") as output:
                            shutil.copyfileobj(source, output)
            publish(staged, destination)
    return destination


def maintain(project, archive_path, action="install", dry_run=False):
    """Keep the original installation API; updates retain a complete rollback copy."""
    destination = skills_directory(project).absolute() / SKILL
    if destination.is_symlink():
        raise ValueError("Refusing to maintain a symlink installation")
    # Refuse symlink parents so project-local operations cannot be redirected.
    if any(parent.is_symlink() for parent in destination.parents):
        raise ValueError("Refusing symlink installation parents")
    if action == "install":
        require_absent(destination)
    elif not (destination / "SKILL.md").is_file():
        raise ValueError(f"No recognized installation: {destination}")
    if action != "install" and any(path.is_symlink() for path in destination.rglob("*")):
        raise ValueError("Refusing an installation containing symlinks")
    if action != "uninstall":
        with ZipFile(archive_path) as archive:
            archive_members(archive)
            corrupt = archive.testzip()
            if corrupt:
                raise ValueError(f"Bad CRC-32 for ZIP member: {corrupt}")
    if dry_run:
        return {"action": action, "destination": str(destination), "dry_run": True}
    if action == "install":
        install(project, archive_path)
        return {"action": action, "destination": str(destination)}
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    backup = destination.with_name("." + destination.name + (".removed-" if action == "uninstall" else ".backup-") + stamp)
    require_absent(backup)
    destination.rename(backup)
    installed_new = False
    installed_identity = None
    try:
        if action == "update":
            install(project, archive_path)
            installed_new = True
            installed_identity = destination.stat()
            # Preserve existing policy including custom fields and values.
            old_policy = backup / "policy.json"
            if old_policy.is_file():
                import json
                from validate_policy import merge_missing, validate
                new_policy = destination / "policy.json"
                previous = json.loads(old_policy.read_text(encoding="utf-8"))
                defaults = json.loads(new_policy.read_text(encoding="utf-8"))
                merged = merge_missing(previous, defaults)
                validate(merged)
                new_policy.write_text(json.dumps(merged, indent=2) + "\n", encoding="utf-8")
    except BaseException:
        if (installed_new and destination.exists() and not destination.is_symlink()
                and os.path.samestat(installed_identity, destination.stat())):
            failed = destination.with_name("." + destination.name + ".failed-" + stamp)
            require_absent(failed)
            destination.rename(failed)
        # Preserve a concurrent creator's unrelated files and leave our backup.
        if not destination.exists():
            backup.rename(destination)
        raise
    return {"action": action, "destination": str(destination), "backup": str(backup)}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, help="install in an existing project's .opencode/skills")
    parser.add_argument("--archive", type=Path, default=DEFAULT_ARCHIVE, help=f"local ZIP (default: {DEFAULT_ARCHIVE.name})")
    parser.add_argument("--action", choices=["install", "update", "uninstall"], default="install")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    try:
        report = maintain(args.project, args.archive, args.action, args.dry_run)
    except Exception as error:
        parser.exit(1, f"Installation failed: {error}\n")
    import json
    print(json.dumps(report))


if __name__ == "__main__":
    main()
