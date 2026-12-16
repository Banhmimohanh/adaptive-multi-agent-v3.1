# Installation, updates and diagnostics

Requirements: Python 3.12+ for tooling and OpenCode V2 for using the skill.
No Python packages are required for installation. Run on the OpenCode server's
machine. Source of truth: [official skill discovery](https://opencode.ai/docs/skills).

```sh
python scripts/build_release.py
python scripts/install_skill.py --archive dist/adaptive-multi-agent-v3.1.1.zip --dry-run
python scripts/install_skill.py --archive dist/adaptive-multi-agent-v3.1.1.zip
python scripts/doctor.py --require-opencode
```

On Linux/macOS use `python3` or `sh scripts/install.sh` with the same arguments.
On Windows use `python` or `powershell -File scripts/install.ps1` if local policy
permits scripts; no execution-policy changes are necessary for Python commands.
The wrappers detect Python availability; doctor detects OpenCode and its version.
Python below 3.12 is outside the tested support contract.

Global target: `~/.config/opencode/skills/adaptive-multi-agent/`, respecting
`XDG_CONFIG_HOME`. Add `--project PATH` to every installer/doctor invocation to
target an existing project's `.opencode/skills/`. No OpenCode config is written.

The original no-argument installer still installs the historical V3.1 archive for
backward compatibility. Pass the V3.1.1 archive explicitly as shown above.

## Update and rollback

```sh
python scripts/install_skill.py --archive dist/adaptive-multi-agent-v3.1.1.zip --action update --dry-run
python scripts/install_skill.py --archive dist/adaptive-multi-agent-v3.1.1.zip --action update
python scripts/install_skill.py --action uninstall --dry-run
python scripts/install_skill.py --action uninstall
```

Updates rename the previous folder to a timestamped sibling backup, stage the
new installation, and restore the old installation if extraction/policy merging
fails. Existing policy values and extension fields are retained; missing defaults
are added. Custom non-policy files remain in the backup for manual reconciliation.
If another process creates a new destination during update, its files are preserved
and the backup is left for manual recovery. Do not run concurrent maintenance.
On migration failure, a newly installed folder is moved to a hidden `.failed-`
sibling before restoring the backup; rollback never recursively deletes it.
These operations are not a filesystem sandbox against hostile concurrent mutation.
Do not keep runtime state inside the immutable skill: use project-scoped
`.opencode/orchestration-state/` and exclude it from Git. Uninstall renames the
skill to a recovery folder rather than deleting it. Backups are hidden from
OpenCode skill discovery because the installer uses a dot-prefixed basename.

For manual rollback, close active skill use, move the new installation aside,
then restore the printed backup to `adaptive-multi-agent`. Compare custom files
before removing a backup. No state database or unrelated configuration is touched.

## Troubleshooting

- Missing skill: check path, case, permission rules and duplicate global/project IDs.
  V2 reloads configuration on changes; `/reload` can force a refresh.
- Existing folder: install refuses to overwrite; use update after reviewing backup behavior.
- Invalid policy: run `python scripts/validate_policy.py PATH`; restore or repair
  the reported field. No silent default substitution by tooling.
- Doctor reports host unavailable: install OpenCode separately; doctor does not
  install providers or probe paid inference. Provider/tool capabilities stay unknown
  until inspected in the actual host.
- ZIP rejection: use the generated Skill Edition ZIP; traversal, symlinks, duplicate
  names and packages exceeding 20 MiB/1000 entries are rejected.
