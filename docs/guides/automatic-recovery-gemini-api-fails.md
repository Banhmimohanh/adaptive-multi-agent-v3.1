# What to Do When a Gemini API Route Fails

Gemini routes fail for different reasons: rate limits, expired authorization, upstream outages, content filters, or deprecated model IDs. Retrying an invalid key wastes time; switching after a timeout without preserving progress can duplicate work.

Adaptive Multi-Agent V3.1 guides recovery through modules 8 (automatic fallback), 9 (circuit breaker and load balancing), and 24 (durable execution). **The repository does not include a tested Gemini integration.** The skill works with error signals and tools your OpenCode host exposes, and the standalone runtime preview uses deterministic local adapters, not Gemini. This guide is the decision procedure to apply when your host reports a Gemini failure.

## 1. Classify the failure before retrying

| Signal | Usually means | Safe response |
| --- | --- | --- |
| 429 or quota message, with `Retry-After` or reset time | Rate limit or exhausted quota | Wait for the stated reset or cool down the route; use an authorized fallback if needed |
| 500, 502, 503, 504, 529, timeout, connection reset | Transient upstream failure | Bounded backoff with jitter, then retry or fall back |
| 401 or 403 | Authentication or permission problem | Stop retrying this route; fix credentials or permissions |
| Model not found or invalid model ID | Configuration or deprecation error | Correct the model ID or select an authorized alternative |
| Safety or content-filter refusal | Policy block | Review the prompt or task scope; do not bypass safeguards |
| Unknown outcome after a side effect | Completion uncertain | Reconcile external state before retrying |

Honor provider reset times rather than guessing. If the route has no known reset, do not loop indefinitely waiting for credit. Authentication and configuration errors require correction or an authorized alternative, not endless retries.

## 2. Preserve verified work first

Before retrying, establish what is already complete and what was in flight. Keep the task IDs, files changed, test results, decisions, remaining work, and budget spent. Distinguish work that is verified from work that merely ran.

In OpenCode, the lead should update the project state files (for example `STATE.md`, `TASKS.json`, `ERRORS.md`) or explain the checkpoint to the user. A prompt can ask for this explicitly:

```text
@adaptive-multi-agent The Gemini route for task-draft failed with a transient
timeout. Checkpoint only the verified findings from the completed read-only
tasks. Do not re-run completed tasks. Identify which unfinished task, if any,
is safe to retry and which route is authorized. Keep my locked lead model.
```

Do not store API keys or raw credentials in state files. If an unfinished operation may have changed an external system, check that system before retrying; a timeout does not prove the request had no effect.

## 3. Fall back only to an authorized route

Choose a configured, authorized route that supports the required tools and can do the task; prefer independent infrastructure when practical. Do not silently swap a locked lead model or preferred model. Record the temporary fallback without overwriting the user's settings.

The fallback may be another configured model or, for high-consequence work, a stronger authorized reviewer. If no compatible route exists or every option would exceed budget, preserve progress and report the blocker. Do not open paid accounts, rotate keys to evade quota, or bypass limits.

## 4. Apply cooldown and circuit-breaking

After a transient failure, temporarily cool down the affected route or provider scope. Use a small number of recovery probes after the cooldown, not a retry storm. Scope the pause to the actual failure domain: a model-specific quota should not disable unrelated providers. If the same route fails repeatedly, stop probing and leave it excluded until there is evidence it recovered.

The [advisory policy](../../adaptive-multi-agent/policy.json) defaults to 120 seconds of cooldown and up to 3 fallback routes per task. These are guidance defaults; the skill cannot enforce them without host error hooks. Keep retries and total attempts within the user's existing budget and permissions.

## 5. Verify the fallback output

A fallback completing is not proof of correctness. Check the acceptance condition: tests, schema validation, file inspection, or source verification. If it fails, mark the attempt failed, keep the evidence, and block dependents until the task passes.

Log the failure scope, retries, route used, and verification result. Never report a provider failure as a wrong model answer, and never present a preview result as real provider failover.

## What the runtime preview actually demonstrates

The separate runtime preview in `runtime/` implements bounded fallback and cooldown with local deterministic adapters. In [examples/runtime-plan.json](../../examples/runtime-plan.json), `worker-unavailable` raises a transient failure (cost 1 local credit) and enters cooldown; `worker-text` is tried next and passes the task's quality gate (cost 2); the reviewer completes (cost 3). The result is 3 attempts and 6 of 10 local credits. The first failed worker is not tried again for that task.

Its SQLite database records the job, tasks, workers, and attempts; there is no separate checkpoint command or checkpoint table. If a run is interrupted, `python -m runtime resume --state DB` marks the running attempt interrupted. The unfinished task becomes eligible for an untried replay-safe route only when both the recorded attempt and the current adapter are marked replay-safe; otherwise it fails as `interrupted_non_replay_safe`. A job whose only remaining work is cooling down must also be resumed explicitly. This is a local mechanics demo, not Gemini integration.

## Try it

1. Run the preview from the repository root with a fresh database:

   ```bash
   python -m runtime start examples/runtime-plan.json --state demo.db
   python -m runtime status --state demo.db
   ```

2. Inspect the attempts: transient failure, successful fallback, successful dependent reviewer.
3. In your real Gemini-connected host, write the failure class and chosen fallback into a state file before retrying.
4. After any fallback, run the acceptance check yourself.

## Limits

There is no automatic Gemini failover or provider billing in this repository. Host retry behaviour depends on the lead agent and OpenCode tools. Checkpoints reduce repeated work but do not guarantee exact replay, especially for side effects. Rate limits, auth errors, and model IDs must be handled with current provider information.

More: [repository README](../../README.md) · [runtime preview](../../runtime/README.md) · [field guides](README.md).
