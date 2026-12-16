# AMA task recipes

These are **illustrative prompts**, not execution traces or benchmark results.
Use `@adaptive-multi-agent` after installing the skill. Each run starts with
actual host capability discovery; no prompt grants new billing or tool rights.

| Case | Prompt and acceptance |
| --- | --- |
| QUICK | “Fix this one-function null check directly. Run the relevant test; skip worker setup.” Accept only the intended return behavior. |
| STANDARD | “Inspect importer and tests in two independent read-only scopes, then patch one verified bug.” Require file evidence and boundary tests. |
| SWARM | “Implement API and documentation concurrently with separate file owners, then independent integration review.” Host parallel tools required. |
| Provider fallback | “If a route fails, classify the error, keep completed work and use an authorized alternative.” Stop on credit exhaustion without restoration evidence. |
| Checkpoint recovery | “Read task/state/decisions, compare files to recorded evidence, resume the first incomplete task.” Reconcile uncertain external side effects before retry. |
| Adaptive effort | “Rate complexity, uncertainty, coupling, consequence and verification 0–4; map only to verified controls.” Report logical vs effective effort separately. |
| Low-cost routing | “Prefer authorized free workers for routine work; preserve my locked lead and cap.” Unknown prices block new charges. |
| Independent review | “Give a second agent read-only diff and acceptance checks after implementation.” Require reproducible findings, not majority voting. |
| Parallel development | “Worker A owns API; B owns docs; serialize shared schema changes.” No two concurrent file writers. |
| Research/documentation | “Collect primary sources separately from writing. Verify dates and citations before claims.” No external publication. |
| Context optimization | “Load only relevant memory and references, reuse verified registry, return concise evidence.” Invalidate caches on changed dependencies. |

For a real offline installed-skill trace, run `python examples/community_demo.py`.
It builds/installs the actual skill into a temporary project, invokes doctor,
executes the local runtime example and checks resume idempotency. It does not
invoke an LLM, load the skill into an OpenCode model context, or compare systems.
