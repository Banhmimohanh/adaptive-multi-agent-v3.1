# Operations reference

This package is a skill, not an agent runtime. Its JSON files are advisory data and examples, not native OpenCode schema. Check installed capabilities and effective configuration before applying them. Do not install plugins automatically or invent API calls. Consult https://opencode.ai/docs/skills for skill discovery, and the documentation matching the installed version for agents and plugins.

## User command examples
- `Load adaptive-multi-agent. Inspect capabilities and list effective agent/model assignments.`
- `Activate SWARM MODE for this task; prefer free models and keep the main model locked.`
- `Change coder model to <provider/model> permanently. Keep fallback separate.`
- `Set researcher fallback models to <provider/model>, <provider/model>.`
- `Disable provider <id> for new tasks; preserve running work where possible.`
- `Show agent performance and provider health; label unknown measurements.`
- `Create a persistent checkpoint.` / `Activate RECOVERY MODE and resume.`
- `Run a bounded multi-agent debate on the competing hypotheses.`
- `Replan the objective; do not repeat the failed approach.`
- `Optimize team for minimum cost.` / `Activate QUICK MODE.`

## Model assignment and fallback
Inspect `opencode models` if the installed CLI supports it. Use exact provider/model IDs from the effective environment. Read the actual native agent or plugin config and its schema. Backup before user-authorized edits; retain unrelated configuration. A permanent selection is different from a temporary fallback. A role may be served by a different configured agent if the tool cannot override its model per invocation. Verify actual execution rather than asserting a model change from text alone.

On retryable failure: checkpoint, classify error scope, honor server retry timing, use bounded retries, temporarily exclude unhealthy routes, dispatch unfinished work with an authorized compatible route, verify. Policy retry count excludes the first request. The fallback cap bounds distinct alternative routes per task. No retries for unchanged invalid authentication/model IDs; do not retry external actions with unknown completion without reconciliation. If the cooldown is too long for the current execution, select another route or stop with a checkpoint. Respect user quotas and permissions.

## Runtime support matrix
| Mechanism | Skill can guide | Requires actual support |
|---|---|---|
| Task decomposition, debate, replanning | Yes | Subagent tool for real multi-agent work |
| Model changes | Yes | Supported agent config/dispatch interface |
| Automatic fallback, circuit breaker | Yes | Error visibility and routing hooks for automatic handling |
| Parallel dispatch, worker messaging | Yes | Concurrent tasks, messaging or shared state runtime |
| Work stealing, leases | Yes | Atomic queue/locking, otherwise lead-managed tasks |
| Workspace isolation | Yes | Git/worktrees/sandbox or serialized writes |
| Durable execution | Yes | Files for manual recovery; runtime for automatic resume |
| Tracing, metrics | Yes | Observable telemetry |
| Background execution | No, not by prompt alone | Active authorized runtime |

## Recommended state ownership
Use `.opencode/orchestration-state/` only if suitable for the project. Templates are read-only starting points; initialize a project-local state directory on first substantial task if needed. Do not store live project state in the globally installed skill. Use one writer or atomic updates. Avoid committing sensitive local state; follow repository rules. Preserve existing AGENTS.md and unrelated work. No API keys, passwords or tokens in registry, state, logs or reports.

## Sources for design inspiration
- OpenCode skills: https://opencode.ai/docs/skills
- Claude Code agent teams: https://code.claude.com/docs/en/agent-teams
- Anthropic agent patterns: https://www.anthropic.com/engineering/building-effective-agents
- AutoGen: https://microsoft.github.io/autogen/stable/
- LangGraph: https://docs.langchain.com/oss/python/langgraph/overview
- OpenAI Agents SDK: https://openai.github.io/openai-agents-python/
- Google ADK: https://adk.dev/

These are design references, not bundled implementations or claims of compatibility.

## Adaptive reasoning (V3.1)
Read `references/adaptive-reasoning.md` when effort selection matters. Commands: `Enable adaptive reasoning for subagents`; `Set coder effort to high for this task`; `Show requested versus effective effort`; `Lock main model and effort`; `Disable adaptive reasoning`. These are natural-language requests, not native CLI syntax. Resolve model-specific supported controls before use. Keep original fallback and budget limits. If adaptive reasoning is disabled, retain the original module 15 guidance.
