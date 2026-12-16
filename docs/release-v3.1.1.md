# V3.1.1 Community Edition — release candidate

Status: prepared for owner review; no v3.1.1 tag or public release created.

## Build and verify

```sh
python scripts/build_release.py
python scripts/validate_package.py
python scripts/validate_policy.py
python scripts/check_repository.py
python -m unittest discover -s tests
node --test plugin/score.test.mjs
python examples/community_demo.py
```

Outputs: `dist/adaptive-multi-agent-v3.1.1.zip` and matching `.zip.sha256`.
The archive has a fixed timestamp, sorted paths, LF text and stored entries.
Two builds must be byte-identical. Packaging contains only immutable skill files;
no live state, credentials, runtime database or local settings are included.
The V3.1 ZIP is historical and preserved unchanged. The skill bodies/defaults
are unchanged, so its internal V3.1 label describes the orchestration specification;
`VERSION` identifies the community tooling/distribution release.

## Migration

Existing manual installations keep the same `adaptive-multi-agent/` folder and
skill ID. No path migration is required. Use the explicit V3.1.1 archive with
`--action update`; see [backup/rollback](installation.md#update-and-rollback).
Keep task state outside the skill bundle. Custom files are retained in backups;
policy values are merged without replacing user settings. The old install API
and default historical archive continue to work.

## Testing and limits

See [verification evidence](verification.md) for executed checks. Matrix workflow
configuration does not establish passing Windows/Linux/macOS hosted CI.
OpenCode provider/tool/effort compatibility is host-specific. No live plugin
integration or comparative inference benchmark is claimed. No token/cost savings
are claimed. The local runtime's credits are not dollars.

## Owner checklist before publication

- Review diff, all test evidence, ZIP contents and SHA-256.
- Decide the [unadopted MIT proposal](license-proposal.md); review authorship and
  third-party rights before adopting a license.
- Run hosted matrix CI and resolve failures; confirm tested platform wording.
- Approve tag `v3.1.1`, release notes and assets explicitly, then publish.
- Public rename/settings/social preview and announcements are separate decisions.
- Do not merge automatically, force-push or replace historical releases.

The existing release-triggered OCI workflow remains available. A future release
must commit its corresponding generated archive at the expected root path, or
update that workflow to consume the deterministic build artifact before publishing.
