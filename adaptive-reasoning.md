# Adaptive Reasoning Effort Controller — V3.1

This is an advisory extension of module 15, not a runtime implementation or native OpenCode schema. It is optional and must not weaken any existing module. Scores are estimates used for routing, not measured intelligence or probabilities. Do not call an expensive model solely to score a simple task.

## 1. Policy precedence and compatibility
1. User authorization, security, provider limits and financial/resource budgets are hard constraints.
2. Respect explicit model and effort choices, including locked lead model and explicit per-task effort. Never silently override these; report conflicts that prevent meeting acceptance criteria.
3. Apply project-specific role/model policies only when authorized and compatible with the above. An explicit role override precedes automatic scoring; a per-task user setting precedes role defaults.
4. Use automatic classification when no applicable explicit setting exists. Model routing remains responsible for capability, tool support, cost and availability. A high effort on a weak model is not equivalent to a stronger model.
5. When the runtime cannot apply a verified effort control, use the current effective default and disclose the limitation if material. Do not install plugins or modify native configuration without the existing authorization rules.

## 2. Task classification rubric
Score each factor with an integer from 0 to 4. Use the anchors below; 1 and 3 are intermediate. Estimate each factor from known requirements and evidence; do not invent missing facts.

| Factor | Weight | 0 | 2 | 4 |
|---|---:|---|---|---|
| Complexity | 30 | Mechanical transform | Several reasoning or coding steps | Novel architecture, difficult algorithm or diagnosis |
| Uncertainty | 25 | Complete known inputs | Some missing evidence or alternatives | Contradictory evidence or substantial unknowns |
| Dependency coupling | 15 | Standalone | Several interacting components | Many tightly coupled dependencies |
| Consequence | 20 | Reversible, low impact | Moderate rework or operational impact | High-impact, security-sensitive or costly error |
| Verification difficulty | 10 | Deterministic quick check | Multiple tests or sources | Hard-to-verify, multi-system or subtle failure modes |

Compute `score = floor(sum(weight * rating / 4) + 0.5)`. Weights must sum to 100; if policy is invalid, use the documented defaults without modifying the user's file and report the issue when relevant. Scores range 0–100. For critical work, apply the high logical effort floor where authorized and supported; if the user's constraints prevent adequate verification, escalate to the lead or report the gap. A high consequence alone never grants additional permissions. Classification is per task, not a fixed label for the entire project.

| Score | Logical effort | Typical use |
|---|---|---|
| 0–19 | minimal | Formatting, deterministic extraction |
| 20–39 | low | Routine search, straightforward documentation |
| 40–64 | medium | Standard implementation, routine debugging |
| 65–84 | high | Difficult debugging, architecture, substantial uncertainty |
| 85–100 | maximum | Highly complex, consequential analysis with difficult verification |

Examples using the default weights (ratings in table order): formatting [0,0,0,0,1] = 3 minimal; routine source search [1,2,0,1,1] = 28 low; typical implementation [2,2,2,2,2] = 50 medium; complex debugging [3,3,3,3,3] = 75 high; complex critical architecture [4,4,4,4,3] = 98 maximum. These are examples, not fixed classifications. Quick mode can skip the calculation for obviously mechanical tasks. Keep scoring overhead proportional to the task.

## 3. Model-specific capability resolution
Logical bands are internal policy labels, not API parameter values. Discover actual provider/model IDs and supported controls from installed configuration, trusted documentation or runtime metadata. Record the control type, allowed values or token range, scope (per invocation, agent config, session config, unavailable), evidence and verification date in `AGENT_REGISTRY.json` or equivalent project state. Unknown means unknown, not supported.

- Discrete effort: map logical bands to verified native values in their documented order. Multiple logical bands may share one native value. Never send unsupported values. When no exact mapping exists, choose the closest authorized adequate supported level; respect budget and user lock. If adequacy cannot be ensured, report or use an authorized alternative.
- Token budget: only map to explicit numeric budgets when the specific provider documents the control and its limits. Enforce context/output limits and existing budget, reserve output/tool capacity, and do not assume thinking tokens are free. `null` in policy means no new limit or spending authority; existing limits still apply. Do not invent token mappings. If no verified mapping exists, keep the current native default.
- Variant selection: use documented variants only if exposed by the actual dispatch/config interface. No assumption that the same model name exposes identical variants across providers.
- Fixed/default/unknown: omit unsupported overrides, retain effective configuration, and state that effort is not independently adjustable when relevant. Prompt-level instructions about reasoning thoroughness are not an API effort change.

A capability override in policy is advisory and must be verified before use. Example shape (illustrative, not a real model or native parameter):

```json
{
  "model_capability_overrides": {
    "<verified-provider/model>": {
      "control_kind": "variant",
      "scope": "per_invocation",
      "mapping": {"minimal":"<verified-value>","low":"<verified-value>","medium":"<verified-value>","high":"<verified-value>","maximum":"<verified-value>"},
      "evidence": "<documentation or runtime evidence>",
      "verified_at": "<ISO-8601 timestamp>"
    }
  }
}
```

Resolve the current model and mapping before each dispatch, including fallback routes. Apply a temporary task-level override only when supported and authorized; do not mutate shared global config for concurrent workers. If only agent-level settings exist, use an already configured compatible agent/variant or request authorization for a persistent change. Never claim the current lead request was changed mid-flight. Report requested logical effort separately from effective native effort, which may be unknown.

## 4. Adaptive feedback and limits
Reassess at a meaningful milestone, changed scope, new dependency or failed quality gate. Default: at most two reassessments and one effort increase per task; these are additional ceilings, never extra allowances beyond existing retry, fallback, improvement and financial limits. If a task is split, use the original parent budget across children; do not reset limits by renaming tasks or recreating workers.

- If the failure is reasoning-related and the model is healthy and capable, consider increasing one supported effort level when likely cheaper than a stronger model. If already at the effective ceiling, use an authorized capable alternative or report a blocker.
- If the failure is overload, timeout, quota or connectivity, use modules 7–9; do not increase thinking effort as a default response to provider failure. Respect cooldown and global concurrency.
- If tools/context/capability are incompatible, select a compatible authorized route; do not assume more effort solves missing tools.
- If the remaining independent work is simpler, decrease its logical effort where supported. Do not remove verification gates, risk controls or review requirements. Avoid oscillation: do not reduce and then increase effort on unchanged evidence.
- Stop escalation when acceptance criteria pass or budget/attempt limits are reached. Preserve verified progress and report unmet criteria.

## 5. Tracking, persistence and commands
When useful, include task ID, factor ratings, score, requested logical effort, effective model/native effort (if observable), capability evidence, reason, previous decision, outcome and actual token/cost metrics (or unknown). Keep concise project-local records, preferably existing task and model-performance records; do not create global live state or store credentials. Record permanent preferences only when explicitly requested and through supported configuration. The optional registry fields and report extensions do not require migration of existing state.

Example natural-language commands (not native CLI commands):
- Enable/disable adaptive reasoning for new tasks; preserve other orchestration features.
- Show requested and effective effort for each subagent, with capability evidence.
- Set coder effort to automatic / high for this task; keep the selected model.
- Lock my main model and its current effort; optimize workers only.
- Set a permanent reviewer effort preference; verify configuration before applying.
- Prefer free models and low effort for routine work; keep critical quality gates.

## 6. Compatibility and verification checklist
- Existing task state, model preferences, fallback routes, memory and budgets remain intact.
- Disabled controller restores original module 15 guidance, not a global effort override.
- Explicit user effort and model locks remain effective; unsupported controls are not sent.
- Fallback resolves the new model's mapping, rather than copying native parameters from the failed provider.
- Overload invokes normal recovery; reasoning failure can trigger bounded quality escalation.
- No increased spending, attempt limits, concurrent worker count or permissions without authorization.
- Quality gates still apply at every effort level; successful dispatch or high effort is not proof of correct work.

These are expected behaviors to validate on the installed OpenCode runtime; this file does not implement or test actual provider calls.
