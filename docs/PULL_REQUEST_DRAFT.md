# feat: prepare AMA V3.1.1 Community Edition

The repository had a working 35-module skill, plugin and local runtime preview,
but lacked policy schema checks, maintenance commands, cross-platform CI and a
complete community contribution path. This change adds those foundations while
preserving the original skill, policy defaults, V3.1 ZIP, plugin and runtime.

## Changes

- Safe install/update/uninstall/dry-run, hidden backup/failed folders and doctor.
- Advisory policy schema/semantic validation, explicit migration proposals and
  nine optional profiles; no native OpenCode configuration changes.
- English README, preserved Vietnamese guide, architecture/security/compatibility
  docs, MkDocs navigation, original branding and social-preview asset.
- Community templates, support, governance and proposed versioned roadmap.
- Deterministic Skill Edition packaging, compatibility fixtures and benchmark
  protocol with unavailable telemetry explicitly null.

## Testing evidence

Windows/Python 3.12.10: 25 unittest tests passed. Node 22.14.0: four scorer test
groups passed. Original package validation, semantic/schema validation, static
checks, strict MkDocs build, real disposable install and local runtime demo passed.
See [verification](verification.md) and the recorded offline trace. No Linux/macOS
hosted CI, live plugin integration or comparative inference results are claimed.

## Compatibility and security

Canonical skill ID/path and original no-argument installer behavior preserved.
Updates preserve policy settings and retain custom files in backups. No recursive
rollback deletion; concurrent maintenance is unsupported. This is advisory
orchestration plus offline tooling, not an enforced API billing controller.

## Pending owner decisions and limits

- No LICENSE adopted: MIT proposal pending authorship/owner review.
- No live rename, settings changes, promotion, tag or public release.
- Push/PR publication remains pending authorization; this file is the review draft.
- Hosted matrix CI must run before platform compatibility claims are broadened.
