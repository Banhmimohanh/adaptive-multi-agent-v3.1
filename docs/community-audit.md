# V3.1.1 community audit and implementation graph

Baseline: `3c8e609e8801c042eefc0134897449dcbb7d9c5a`, clean clone,
branch `community/v3.1.1`. All tracked source, documentation, workflows,
templates, ZIP paths and history were inventoried before implementation.

## Findings

- The installable source already has a stable path: `adaptive-multi-agent/`.
  Keep it canonical rather than break existing links and installation paths.
- The V3.1 ZIP contains 19 files and matches source. Preserve it as historical
  distribution; build V3.1.1 separately with fixed timestamps and checksums.
- All 35 numbered skill modules exist. They are advisory instructions, not
  an executable scheduler or financial enforcement boundary.
- The merged runtime preview provides serial local adapters and SQLite recovery.
  Its integer credits do not cap external API billing. Preserve it independently.
- Installer validates hostile ZIP paths and stages extraction, but lacks update,
  uninstall, dry-run and diagnostics. Existing installations must remain protected.
- CI currently runs only Linux. Policy parses as JSON but lacks a schema and
  semantic validation. No regression fixture protects modules or policy fields.
- The optional plugin scorer has tests; loading the plugin in a host is a
  separate integration check, not established by those tests.
- No project license is selected. MIT is a proposal requiring owner approval.
  Public source availability does not itself grant an open-source license.
- Existing community files and static website are useful foundations; English
  contribution guidance, governance, support and release/migration guides are missing.
- No controlled orchestration comparison exists. Historical package timing is
  not evidence of token savings, model quality or cross-system performance.

## Task graph

| ID | Depends on | Owner | Acceptance / verification |
| --- | --- | --- | --- |
| A audit | — | lead + read-only agents | baseline inventory and executed existing tests |
| B compatibility | A | lead | unchanged 35 module bodies and policy-field fixture |
| C tooling | A,B | repository engineer | schema, profiles, maintenance commands; adversarial tests |
| D community/docs | A | documentation worker | relative links, honest capability matrix, approval drafts |
| E release/CI | B,C,D | lead | deterministic ZIP, SHA-256, matrix workflow, validation |
| F demonstrations | C,E | QA | disposable install/doctor and local runtime trace |
| G review | B–F | independent reviewer + lead | diff inspection, tests, recorded limitations |

## Environment and limits

Lead remains `xingchi/gpt-6.1-sol`. Native catalog: 99 chat entries across
16 providers; catalog prices are not verified account billing. Eight configured
custom agents plus built-in explore/general are available. No per-dispatch native
effort control was established; logical high effort applies to architecture and
security, medium to implementation, low to mechanical documentation.
Researcher dispatch on configured DeepSeek failed with free quota exhaustion;
do not retry that route without restoration evidence. No new paid model calls,
subscriptions, live settings, rename, license adoption or release publication
are authorized by this audit. Local validation uses portable Python 3.12.10.

## Approval gates

License adoption, live repository rename/settings, public release publication
and promotional submissions remain owner decisions. Draft files describe the
specific proposed changes. No claimed CI result until an actual workflow runs.
