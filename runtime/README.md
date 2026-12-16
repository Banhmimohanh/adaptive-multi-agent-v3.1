# Local orchestration runtime preview

This standalone Python 3.12+ runner exercises the V3.1 orchestration rules with deterministic local adapters. It needs no OpenCode server, API key, or provider account. The OpenCode skill and optional scoring plugin are separate.

## Try the example

Run these commands from the repository root. Choose a new state database for each fresh run:

```bash
python -m runtime start examples/runtime-plan.json --state demo.db
python -m runtime status --state demo.db
```

The first draft worker deliberately signals a transient failure. The next compatible worker returns text that passes the quality gate; the reviewer then runs. The report records three attempts for **6 of 10 local credits**.

To run without holding the CLI open, use a new database and add `--background`:

```bash
python -m runtime start examples/runtime-plan.json --state background.db --background
python -m runtime status --state background.db
```

The launch report includes the process ID. If a run was interrupted, or it returned `waiting` because of a cooldown, run `python -m runtime resume --state background.db`. `status` returns a read-only snapshot. A terminal failure exits `1` for `start` and `resume`; an invalid command or state exits `2`.

## What executes

| Capability | Implementation |
| --- | --- |
| Dynamic team formation | Match each task to the workers whose declared roles include its role. |
| Model routing | Prefer the least expensive eligible route, breaking ties by worker ID. Record the declared model with each attempt. |
| Adaptive reasoning | Score five ratings with V3.1 weights and record the recommended effort. |
| Bounded fallback | Move to the next eligible worker on a transient error; attempt each worker at most once per task. |
| Circuit breaker | Track transient errors per worker, skip cooling routes and reserve a probe after cooldown. |
| Persistent memory | Store the plan, task outcomes, worker health and attempts in SQLite. |
| Recovery | Keep verified work and previous debits. Retry interrupted work only through an untried replay-safe route when the interrupted adapter was replay-safe. |
| Background work | Launch a detached process for the built-in adapters. A SQLite lease prevents two processes from executing the same state database at once. |
| Budget | Commit the debit before the adapter runs and reject attempts that would exceed the integer credit cap. |
| Quality gate | Require result text to contain `expect`; a failing task blocks its dependents. |

## Plan format and boundaries

The [example plan](../examples/runtime-plan.json) defines `budget`, `workers`, and `tasks`. Workers declare `id`, `roles`, `model`, `cost`, and `handler`. Tasks declare `id`, `role`, `input`, `ratings`, `requires`, and `expect`. Ratings are five integers from 0 to 4, in order: complexity, uncertainty, dependencies, consequence and verification difficulty.

The CLI authorizes `text` (returns input) and `unavailable` (raises a transient failure). Trusted Python callers may supply `runtime.Adapter` callbacks for foreground runs. The built-in execution is serial; model names identify routes and the effort score is advisory. Budget credits are local accounting units. Real inference, remote provider authentication and billing require a separate integration.

The state database (`job`, `tasks`, `workers`, and `attempts`) contains plan inputs and task results. Keep it local. If cloning or archiving a run for recovery, preserve the state while the runner is idle. The original V3.1 distribution ZIP is unchanged.
