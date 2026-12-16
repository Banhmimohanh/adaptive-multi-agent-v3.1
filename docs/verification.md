# Verification evidence

Baseline: Windows, Python 3.12.10, clean commit 3c8e609.
Original package validator passed (19 files); all 14 original unittest tests passed.
Node 22.14.0 portable binary SHA-256 matched official SHASUMS256.txt.
Original scorer: 4/4 test groups passed, including all 3,125 rating combinations
with and without critical floor.

Community checks executed locally:

| Check | Actual outcome |
| --- | --- |
| Python unittest discovery | 28/28 passed, including original 14 and three website contract tests |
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
or provider billing result is claimed. Wrapper execution remains pending.
Static secret-pattern scanning cannot prove absence of secrets.

## Published bilingual website (2026-12-16)

- Live URL: https://banhmimohanh.github.io/adaptive-multi-agent-v3.1/
- GitHub Pages source verified in repository settings: `community/v3.1.1`, `/docs`.
  No merge into `main` or release publication was performed.
- Repository homepage verified through the public GitHub API as the same URL.
- Published HTML returned HTTPS 200 and loaded the bilingual guide, CSS and logo.
  Browser verification found 11 sections, seven copy controls, 12 repository links,
  and working English switching with the first prompt translated.
- All 6,250 calculator combinations passed again on the live deployment.
- Local browser checks at 390px passed menu, search, platform, language and theme
  interactions without horizontal overflow. JavaScript syntax check passed.
- Social preview JPEG returned 200 from the published branch (39,040 bytes).
- Source publication: `d4677b4647d4ecb41ceb144c4737409eacd29384`; binary asset
  upload: `dbc8dc29900249a0004c026c464ba0fec1edd65a`.
- Remote/local content comparison ignoring end-of-line whitespace found only two
  original issue templates retained on the remote branch. Immutable skill, plugin,
  runtime and historical archive content was preserved.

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
