# Adaptive Reasoning Effort for Coding Agents

Sending every task at maximum reasoning wastes latency and money on routine work. Using minimal reasoning for a security migration risks a confident but shallow answer. Adaptive Multi-Agent V3.1 adds an advisory five-factor rubric that estimates a logical effort band before work begins. It does not guarantee model behaviour, and it does not replace user choices or provider budgets.

## The five-factor rubric

Rate each factor from 0 to 4 using the task description and evidence you have:

| Factor | Weight | Rating 0 | Rating 4 |
| --- | ---: | --- | --- |
| Complexity | 30 | Mechanical, single-step change | Novel architecture or difficult diagnosis |
| Uncertainty | 25 | Inputs known, outcome predictable | Contradictory evidence, major unknowns |
| Dependencies | 15 | Standalone task | Many coupled components or services |
| Consequence | 20 | Low-impact, reversible | Security-sensitive or costly if wrong |
| Verification difficulty | 10 | One deterministic check | Subtle, multi-system validation |

Compute the score with half-up rounding:

```text
score = round((30*complexity + 25*uncertainty + 15*dependencies
             + 20*consequence + 10*verification_difficulty) / 4)
```

The result is an integer from 0 to 100:

| Score | Logical effort | Typical work |
| ---: | --- | --- |
| 0–19 | minimal | Formatting, deterministic extraction |
| 20–39 | low | Routine search, small local edits |
| 40–64 | medium | Standard implementation, ordinary debugging |
| 65–84 | high | Difficult debugging, design, substantial uncertainty |
| 85–100 | maximum | Complex, consequential work with hard verification |

For example, ratings `[2, 2, 2, 2, 2]` give 50 → **medium**, and `[4, 4, 4, 4, 3]` give 98 → **maximum**. If `critical: true`, the recommendation is raised to at least **high** even when the score is lower; the score itself is unchanged. Ratings are estimates for routing, not a measure of model intelligence.

## From logical band to real action

A logical band is not a provider parameter. Use it in this order:

1. **Respect explicit choices first.** A user-specified effort level, locked lead model, or role override takes precedence. The rubric must not silently override them.
2. **Resolve the band to a verified control.** Some hosts expose model-specific reasoning settings; others do not. Only use controls you can confirm. If the host or model lacks a verified effort control, keep the effective default and disclose the difference when it matters.
3. **Pair effort with capability.** High effort on a weak model is not the same as using a capable model. If a high or maximum band route cannot meet the acceptance check, consider a stronger authorized model within budget. After a reasoning failure, one bounded effort increase on the same healthy model can be tried before upgrading, when cost-effective.
4. **Reassess after evidence.** Downshift remaining simple work after discovery; raise the band if new constraints or failed checks increase uncertainty. Do not rescore after every trivial tool call.
5. **Use the right recovery path.** Overload, quota exhaustion, or timeouts belong to fallback and cooldown rules. A missing tool means routing to a compatible agent.

The rubric must never authorize extra paid calls, extra attempts, or extra review rounds. Those remain bounded by existing permissions and budgets.

## Using the optional scorer

The repository includes an optional OpenCode V2 plugin in `plugin/` that adds a tool named `adaptive_reasoning_effort`. It accepts the five integer ratings and an optional `critical` boolean:

```json
{
  "complexity": 2,
  "uncertainty": 2,
  "dependencies": 2,
  "consequence": 2,
  "verification_difficulty": 2,
  "critical": false
}
```

For these inputs the scorer returns: `Recommended logical effort: medium (score 50/100; advisory only).` With `critical: true` and a lower score it returns at least `high`.

Enable the plugin separately by adding `./plugin` to the `plugins` array in your project `opencode.json` or `opencode.jsonc` ([plugin README](../../plugin/README.md)). The pure scoring tests pass in CI with `node --test plugin/score.test.mjs`, but actual tool registration was not observed in this repository's isolated OpenCode tests. Treat host loading as unverified until you see the tool yourself. The plugin only returns a recommendation and never changes model configuration.

The standalone runtime preview also scores each task's `ratings` and records the recommended effort in its report. That is a deterministic local demonstration, not proof of provider-side reasoning control.

## Putting it together

Consider a small single-file fix: `[1, 1, 1, 2, 1]` scores 30 → low. Keep scope tight, use the simplest capable route, and run the focused test. A cross-service migration with unknown data shape and expensive failure might rate `[4, 4, 4, 4, 3]` → 98 maximum; checkpoint progress and plan independent verification. A critical but straightforward patch may score low, yet `critical: true` still recommends at least high effort because the consequence is severe.

## Try it

1. Rate an upcoming task from 0 to 4 on the five factors and compute the score.
2. Compare the band with the controls your host actually supports, and record any gap instead of inventing a setting.
3. Check the same task with `critical: true`; the recommendation should be at least high while the score stays unchanged.
4. Install the skill with `python scripts/install_skill.py` (Python 3.12+) and read the [rubric reference](../../adaptive-multi-agent/references/adaptive-reasoning.md) and [policy](../../adaptive-multi-agent/policy.json).

## Scope and limits

The rubric is an advisory extension of module 15, not a native OpenCode schema, billing control, or runtime guarantee. Scores are subjective estimates. Lower bands do not prove token savings, and higher bands do not guarantee better answers. The plugin is optional and its host registration remains unverified in the repository's tests. Always keep explicit user effort settings, locked models, permissions, and budgets intact.

More: [repository README](../../README.md) · [field guides](README.md) · [runtime preview](../../runtime/README.md).
