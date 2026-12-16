# Owner-review community launch plan

Nothing on this page has been published or applied to repository settings.

## Branding and naming due diligence

Use **AMA — Adaptive Multi-Agent for OpenCode** in titles to avoid ambiguity.
“Adaptive multi-agent” is a descriptive phrase used by many projects: the public
[GitHub search](https://github.com/search?q=%22adaptive-multi-agent%22&type=repositories)
returned 323 matches on 2026-12-16, including
[AgentFlow](https://github.com/venkatapgummadi/agentflow) and
[AgentIoT](https://github.com/HySonLab/AgentIoT). This establishes discoverability
overlap, not trademark clearance. AMA also commonly means “Ask Me Anything”.
Retain the full descriptive name and owner namespace; no claim of exclusive name
ownership or legal clearance is made. Complete trademark/domain review before
finalizing a standalone commercial brand.

## Proposed settings — owner approval required

Description: “AMA: an OpenCode skill for adaptive multi-agent workflows, scoped
delegation, reasoning effort, checkpoint recovery and evidence-based verification.”

Topics: `ai-agents`, `multi-agent`, `agent-orchestration`, `opencode`,
`agent-harness`, `agent-skills`, `llm`, `coding-agent`, `model-routing`,
`autonomous-agents`, `context-engineering`, `token-optimization`,
`persistent-memory`, `agentic-ai`.

Social preview: `docs/assets/social-preview.jpeg`, captured and visually verified
from the original HTML/SVG design. Do not upload without approving the public-settings change.

Discussions categories: Announcements (announcement), General (open), Questions
and answers (Q&A), Ideas (open), Show and tell (open), Integrations (open),
Community benchmarks (open). Review existing categories before creating duplicates.

Rename proposal: `adaptive-multi-agent-v3.1` → `adaptive-multi-agent`.
Before renaming: verify destination availability and owner rights, preserve tags,
record Pages/OCI/remotes/links, and coordinate with existing users. After approval:
rename once, update README/badges/workflow references, update clone URLs and Pages
path, verify old GitHub redirects and release downloads, and document migration.
Keep one repository and use tags/releases for future versions. No force pushes.

## Actionable issue drafts — search for duplicates before publication

| Proposed issue / labels | Problem and bounded scope | Acceptance | Relevant files |
| --- | --- | --- | --- |
| Verify Linux/macOS integration · compatibility, help wanted | Hosted static tests do not establish real OpenCode discovery; add disposable host fixture | Record OS/OpenCode versions, install/load/doctor/uninstall evidence without model spending | `.github/workflows/community.yml`, `scripts/doctor.py` |
| Add runtime usage telemetry · enhancement, roadmap | Local credits lack token/cost evidence; define redacted event API | Null/zero semantics, main/worker accounting, privacy tests, no secrets in events | `runtime/_runner.py`, `benchmarks/result-template.json` |
| Design native provider fallback · enhancement, compatibility | Preview has local callbacks only; propose one opt-in provider adapter | Mock 429/503/auth failures, bounded retry/cooldown and no billing-cap claims | `runtime/_plan.py`, `docs/architecture.md` |
| Extend persistent recovery tests · help wanted, security | Process interruption and uncertain external effects need adapter conformance | Crash-injection fixture proves no replay of non-idempotent side effect | `tests/test_runtime.py`, `runtime/_runner.py` |
| Provider capability profiles · good first issue, documentation | Host-specific tools/effort/prices are unknown | Add source-dated synthetic profile and validation; no real keys | `docs/compatibility.md`, `adaptive-multi-agent/templates/state/AGENT_REGISTRY.json` |
| Frozen comparative benchmark fixtures · benchmark, help wanted | Scenario descriptions are insufficient for fair multi-file comparison | Identical input commit/tests, repeated-trial runner and raw evidence with unobservable values null | `benchmarks/scenarios.json`, `benchmarks/PROTOCOL.md` |
| Verify native plugin loading · compatibility, enhancement | Scorer tests do not prove V2 host registration | Isolated project loads tool, returns expected score, preserves unrelated config | `plugin/index.ts`, `plugin/README.md` |
| Injection and memory-poisoning fixtures · security, help wanted | Prompt-level policies need adversarial evidence | Synthetic malicious worker/memory content cannot grant permissions; limitations documented | `docs/security-model.md`, `tests/` |
| Measure context loading overhead · performance, benchmark | No measured savings from selective references | Compare fixed prompts and models over five trials; report tokens/variance or null blockers | `benchmarks/PROTOCOL.md`, `adaptive-multi-agent/references/operations.md` |
| Translate community guides · good first issue, documentation | Vietnamese users need parity beyond preserved README | Translate installation/configuration accurately; verify links and commands | `README.vi.md`, `docs/installation.md`, `docs/configuration.md` |

## Legitimate submission opportunities

[Awesome OpenCode](https://github.com/awesome-opencode/awesome-opencode) is an
existing curated list (public repository verified this session). Read its current
contribution rules before proposing one useful entry after licensing/release gates.
[Awesome AI Agents](https://github.com/e2b-dev/awesome-ai-agents),
[OpenCode community](https://opencode.ai/docs/ecosystem), and skill directories
are candidate destinations; eligibility and current submission rules remain to
be checked. No endorsement or acceptance is implied.

For Reddit, Hacker News, relevant Discord communities and GitHub Discussions,
read each venue's self-promotion rules and disclose maintainer affiliation. Submit
only once where useful; do not cross-post automatically or manufacture engagement.

## Announcement draft — publish only after explicit approval

> AMA — Adaptive Multi-Agent has a V3.1.1 Community Edition release candidate
> for review. It preserves the 35-module OpenCode skill and adds safer installation
> maintenance, policy validation, documentation and contribution infrastructure.
> It is an advisory skill; the optional local runtime remains a separate preview.
> We welcome reproducible compatibility reports and reviews of the release evidence.
> Licensing and final publication are pending owner decisions. No token-saving or
> model-quality advantage is claimed.

Curated-list submission draft:

> **AMA — Adaptive Multi-Agent:** OpenCode skill for scoped delegation, adaptive
> reasoning recommendations and evidence-based recovery, with offline installation
> and policy validation. Please consider this entry once its license and release
> are finalized. Maintainer affiliation: repository owner/contributor.
