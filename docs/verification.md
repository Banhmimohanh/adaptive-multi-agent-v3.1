# Verification evidence

Baseline: Windows, Python 3.12.10, clean commit 3c8e609.
Original package validator passed (19 files); all 14 original unittest tests passed.
Node 22.14.0 portable binary SHA-256 matched official SHASUMS256.txt.
Original scorer: 4/4 test groups passed, including all 3,125 rating combinations
with and without critical floor.

Community checks executed locally:

| Check | Actual outcome |
| --- | --- |
| Python unittest discovery | 25/25 passed, including original 14 and 11 community tests |
| Original V3.1 package validation | 19 files match historical ZIP |
| Policy semantic + Draft 2020-12 schema validation | passed with jsonschema 4.23.0 |
| JavaScript scorer | 4/4 test groups passed |
| Strict MkDocs build | passed; unlisted auxiliary pages reported as informational |
| Repository static scan | local Markdown links, JSON, fences, SVG and common secret patterns passed |
| Community demo | 35 installed modules, valid policy, 3 local attempts, 6 credits, idempotent resume, 0 model calls |
| Preservation diff | skill source, V3.1 ZIP, plugin and runtime unchanged against baseline |
| Reproducibility | two temporary ZIP builds byte-identical in regression test |
| Browser preview | landing banner loaded; no horizontal overflow at observed 1000px viewport; social graphic captured |

Raw offline demo: [community-trace.json](../examples/community-trace.json).
Skill ZIP SHA-256: `e7dbd11b3ede6c16bbcf586f66214b77f0849311316f46c8404470a54499de54`.
The 19 immutable skill files retain their V3.1 specification label; V3.1.1 denotes
the community distribution/tooling release.

No hosted CI, Linux/macOS execution, live plugin integration, comparative inference
or provider billing result is claimed. Wrapper execution and mobile viewport tests
remain pending. Static secret-pattern scanning cannot prove absence of secrets.

The first worker QA report was rejected: it cited stale missing-runtime notes and
contained incorrect Python type/formula claims. A subsequent worker reply lacked
stdout/exit evidence and is not counted as independent test proof. Lead command
output establishes the results above; additional read-only review is recorded
separately when available.

Independent explore review found rollback deletion and build truncation risks.
Both original failure sequences were corrected and regression-tested. The reviewer
confirmed those sequences fixed and noted residual filesystem TOCTOU under hostile
concurrent mutation. Rollback was subsequently changed to preserve failed folders
by rename rather than recursive deletion. Run maintenance serially.
