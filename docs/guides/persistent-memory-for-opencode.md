# Persistent Memory for OpenCode

Long tasks often outlive a single context window or session. Persistent project memory keeps the goal, verified findings, decisions, errors, and remaining work available so the next session does not rediscover everything. Adaptive Multi-Agent V3.1 includes optional project-state templates and guidance in modules 23 and 24. It does not run a memory database or automatically compress context.

There are two distinct layers in this repository:

1. **Advisory state files** for the OpenCode lead and collaborators, kept in a project directory such as `.opencode/orchestration-state/`.
2. **The standalone runtime preview's SQLite database**, which stores its own plan, tasks, workers, and attempts for local execution and recovery.

The runtime does not read the advisory markdown templates. Keep the boundary clear.

## What to store in advisory state

The skill ships templates under `adaptive-multi-agent/templates/state/`: `GOALS.md`, `STATE.md`, `TASKS.json`, `DECISIONS.md`, `MEMORY.md`, `ERRORS.md`, `AGENT_REGISTRY.json`, `PROVIDER_STATUS.json`, `MODEL_PERFORMANCE.json`, `BUDGET.json`, and `CHECKPOINTS.json`. Create only the files that are useful.

| File | Keep it for |
| --- | --- |
| `STATE.md` | Objective, mode, milestone, verified evidence, active tasks and owners, pending work, artifacts, budget remaining, blockers, next action |
| `TASKS.json` | Task states and dependencies; the template lists PENDING through CANCELLED |
| `DECISIONS.md` | Date, decision, rationale, alternatives, evidence, scope |
| `MEMORY.md` | Verified findings with provenance, version, status, timestamp; label assumptions and hypotheses |
| `ERRORS.md` | Task ID, failure scope, sanitized error, retryability, actions, result, next step |
| `CHECKPOINTS.json` | Durable checkpoints for substantial milestones or risky operations |
| `AGENT_REGISTRY.json` / `PROVIDER_STATUS.json` | Configured role/agent/model IDs and observed provider health only |

To copy the templates after a project-local install, run from the project root:

```bash
mkdir -p .opencode/orchestration-state
cp .opencode/skills/adaptive-multi-agent/templates/state/STATE.md \
   .opencode/skills/adaptive-multi-agent/templates/state/TASKS.json \
   .opencode/skills/adaptive-multi-agent/templates/state/CHECKPOINTS.json \
   .opencode/orchestration-state/
```

A compact `STATE.md` example:

```markdown
# Project execution state

- Objective: Fix quoted-comma handling in CSV import
- Mode: STANDARD
- Current milestone: implementation complete, review pending
- Verified work and evidence: tests/test_import.py passes locally
- Active tasks / owners: review (reviewer agent)
- Pending tasks: edge-case test for escaped quotes
- Changes / artifacts: src/importer.py, tests/test_import.py
- Budget remaining: not reported by host
- Blockers: none
- Next action: inspect reviewer findings and run full suite
```

Keep entries concise, factual, and versioned. Use one designated writer or atomic writes if multiple agents might update a file. Do not let workers overwrite one another's state. Record only observable measurements; leave unknown costs or token counts as unknown.

## What never belongs in memory

No API keys, bearer tokens, passwords, cookies, or credentials of any kind. Do not store raw conversation histories, customer data, or personal information. A state file is not a secure secret store. If a temporary instruction is superseded, record the decision and remove the stale guidance rather than turning it into a permanent rule without authorization.

## Resuming with the skill

The skill can guide a restart procedure:

1. Reload the goal, state, tasks, decisions, and open errors.
2. Validate the environment and permissions, since tools or providers may have changed.
3. Reconcile stale claims and any action whose completion is uncertain. Check external systems before repeating side effects.
4. Verify that recorded "completed" work still matches the current files and tests.
5. Resume from the latest verified checkpoint and update state when the milestone changes.

A prompt that asks for this explicitly:

```text
@adaptive-multi-agent Recover this task from .opencode/orchestration-state.
Reload STATE.md, TASKS.json, ERRORS.md, and DECISIONS.md. Validate completed
work against the current files, reconcile any interrupted task, keep my locked
model, and tell me the smallest next verified step.
```

These files enable recovery, but durable state alone does not guarantee an automatic restart or exact replay.

## How the runtime preview persists state

The standalone runtime stores everything in the SQLite file passed with `--state`: tables `job`, `tasks`, `workers`, and `attempts`. That file contains plan inputs, task outputs, worker health, and attempt history. Keep it local; if you archive a run for recovery, copy it while the runner is idle.

```bash
python -m runtime start examples/runtime-plan.json --state demo.db
python -m runtime status --state demo.db
```

`status` is a read-only snapshot. `python -m runtime resume --state demo.db` continues a waiting or interrupted run. The runtime uses a SQLite lease to prevent two processes executing the same database. If an attempt was interrupted mid-run, recovery marks it `interrupted`; the task becomes pending only when both the recorded attempt and the current adapter are replay-safe. Dispatch then still requires an untried replay-safe route. Otherwise the task fails with `interrupted_non_replay_safe` or `no_replay_safe_route`, so side effects are not blindly repeated.

## Limits

- **No automatic memory service.** The skill provides guidance and templates; it does not vectorize, embed, summarize, or share memory across projects.
- **Not the same as runtime state.** Editing `.opencode/orchestration-state/` will not change a runtime preview plan or its SQLite job. Conversely, the runtime does not populate those templates.
- **Recovery is bounded.** Checkpoints help avoid repeated work but do not guarantee an interrupted external call can be replayed. Reconcile unknown outcomes first.
- **Privacy is your responsibility.** Do not copy secrets or sensitive data into either layer. The runtime state database includes task inputs and outputs, so treat it as private project data.

## Try it

1. Create `.opencode/orchestration-state/` and copy two or three templates you will actually maintain.
2. Fill in `STATE.md` for a current task, including an acceptance check and the next action.
3. Start a fresh session and ask the lead to resume from those files.
4. Compare its summary with the files and tests before letting it continue.

More: [repository README](../../README.md) · [state templates](../../adaptive-multi-agent/templates/state/STATE.md) · [runtime preview](../../runtime/README.md) · [field guides](README.md).
