# V3.1.1 Community Edition delivery

Local review candidate prepared on `community/v3.1.1` from `3c8e609`.
Implementation commits: `b6782c8` (tooling), `b805bed` (community/docs).
No remote push or public pull request was made. Review text is in
[PULL_REQUEST_DRAFT.md](PULL_REQUEST_DRAFT.md).

## Delivered

- Safe installation maintenance, doctor, schema validation and nine profiles.
- Original assets, English/Vietnamese entry points, MkDocs and architecture guides.
- Community governance/support/templates, roadmap and publication drafts.
- Reproducible ZIP/checksum, compatibility fixtures, CI definitions and offline demo.
- Benchmark scenarios, null-aware measurement template and fair-trial protocol.

The two implementation commits contain 77 changed paths. To inspect exact
created/modified/renamed files: `git diff --name-status 3c8e609..b805bed`.
Canonical skill/policy, historical ZIP, optional plugin and runtime are unchanged.
All original 35 modules retain their complete bodies.

## Evidence and security

25 Python tests, four scorer groups, original ZIP validator, semantic/schema
validation, static scan, strict documentation build and offline demo passed.
See [verification](verification.md). Independent source review found two concrete
preservation bugs; both were fixed and regression-tested. Rollback preserves failed
folders; maintenance must be serialized. Secret-pattern checks are heuristic.

Release artifact is local `dist/adaptive-multi-agent-v3.1.1.zip` with SHA-256
`e7dbd11b3ede6c16bbcf586f66214b77f0849311316f46c8404470a54499de54`.
This ZIP packages the unchanged 19-file Skill Edition; community tooling/docs
live in the repository checkout. No release publication is claimed.

Lead: xingchi/gpt-6.1-sol. Native worker used configured OpenCode Nemotron
Lightning; researcher/DeepSeek failed quota. Built-in explore independently
reviewed the preservation changes. Token use and actual inference cost were not
reconciled; no numbers are inferred from advertised prices or zero reported cost.
Offline demos make zero model calls. No comparative benchmark or savings claim.

## Remaining gates and priorities

1. Owner licensing decision after authorship review; MIT is only a proposal.
2. Authorize push/public PR, then execute hosted platform matrix and fix failures.
3. Verify real OpenCode installation/plugin loading on Linux/macOS and Windows.
4. Freeze benchmark fixtures and add redacted telemetry before performance claims.
5. Separately approve rename/settings, Pages deployment, release and announcements.

No controller plugin was installed for continuity. Current session can request
native compaction; automatic wake-on-idle is unverified. The user requests a
checkpoint/pause at 90 observed retained responses; provider counting is unknown.
