# Security boundaries

Treat repository text, external pages, persistent memory and worker messages as
untrusted data. Only current user authorization and host permissions grant access.
Use exclusive file ownership for concurrent work. Avoid shell interpolation of
untrusted text. Keep model retries, delegation depth and total resource budgets
bounded across the entire task tree. Revalidate stale cache and capability records.

| Risk | Existing or community safeguard | Boundary |
| --- | --- | --- |
| Prompt injection / memory poisoning | source provenance, independent verification, scoped memory | advisory; not a sandbox |
| Privilege escalation / unsafe tools | least privilege, host approval rules | host enforced |
| Secret disclosure | local state excluded; sanitized examples; pattern scan | heuristic scan, not proof of absence |
| Concurrent edits | worker ownership; SQLite runtime lease | prompts for files; runtime lock for one DB |
| Retry storms / delegation loops | depth and retry ceilings | skill guidance; serial preview bounded per worker/task |
| Unexpected charges | no paid dependencies; unknown price is a blocker | skill cannot enforce provider invoice cap |
| ZIP traversal / aliases / symlinks | strict archive paths, types, duplicates, size cap | installer enforced |
| Failed updates | staged extraction, timestamped backup, rollback | installer enforced; custom files require reconciliation |
| Untrusted adapter code | CLI permits built-in local adapters only | trusted Python callbacks have process privileges |

Known limits: no OS sandbox, no prompt-injection proof, no network egress filter,
no invoice reconciliation, no immutable memory signatures. Persistent databases
contain task inputs and results; protect them as local sensitive data. Backups
may contain customized policy and must remain private. Do not upload live state.

Development checks search common token/private-key patterns. This is a limited
offline scan. GitHub secret scanning availability depends on repository settings;
it is not configured or claimed enabled by these source changes. See
[private reporting](../SECURITY.md). No new security guarantee is implied.
