# 45–60 second demo recording script

A short screen recording for GitHub Discussions, YouTube Shorts, or a social post. Everything shown runs locally with Python 3.12+ and needs no API key or model call.

## Before recording

- Use a clean terminal at the repository root.
- Increase terminal font size and clear the screen.
- Start with a fresh database file (for example delete `demo.db` or use a new name); each runtime `start` needs a new state database.
- Have the repository URL ready as an end card: `github.com/Banhmimohanh/adaptive-multi-agent-v3.2-omo`.
- Do not imply that the local runtime calls a real model or provider. The example uses deterministic local adapters and local credits.

## Shot list

| Time | On screen | Caption / narration |
| --- | --- | --- |
| 0–5s | Title card: **"An agent failed mid-task. Now what?"** | "Most multi-agent demos show the happy path. Let's show the failure path." |
| 5–16s | Run `python examples/demo.py` and show the output | "First, validate and install the skill into a throwaway project." |
| 16–20s | Point at `OK: 20 skill files match...` | "The skill source matches the release ZIP. The demo also compares the installed SKILL.md byte for byte." |
| 20–25s | Run `python -m runtime start examples/runtime-plan.json --state demo.db` | "Now run a small plan: draft, then review." |
| 25–38s | Highlight the attempts list: `worker-unavailable` → `transient_failure`, then `worker-text` → `completed`, then `reviewer-1` → `completed` | "The first worker fails. The next compatible route takes over, the quality gate passes, and the reviewer runs." |
| 38–45s | Highlight `"spent": 6, "budget": 10` and the review task effort fields | "Three attempts, six of ten local credits, with effort recommendations recorded per task." |
| 45–55s | Run `python -m runtime status --state demo.db` briefly, then show the end card | "State is saved in SQLite, so you can inspect the run later or resume it if unfinished. The runtime preview uses local adapters — no hidden API calls." |
| 55–60s | End card: repo URL + `python -m runtime start examples/runtime-plan.json --state demo.db` | "Code, limits, and the example plan are in the repo." |

## Expected demo output

`python examples/demo.py` prints lines like:

```text
OK: 20 skill files match adaptive-multi-agent-v3.2-omo.zip; frontmatter and JSON checked.
Installed adaptive-multi-agent to <temporary project>/.opencode/skills/adaptive-multi-agent
OK: project-local SKILL.md matches the release ZIP byte for byte.
```

The runtime report contains these key values (formatted for readability; the command prints JSON):

```json
{
  "status": "completed",
  "budget": 10,
  "spent": 6,
  "attempts": [
    {"id": 1, "task": "task-draft", "worker": "worker-unavailable", "cost": 1, "status": "transient_failure"},
    {"id": 2, "task": "task-draft", "worker": "worker-text", "cost": 2, "status": "completed"},
    {"id": 3, "task": "task-review", "worker": "reviewer-1", "cost": 3, "status": "completed"}
  ]
}
```

## Exact commands

```bash
python examples/demo.py
python -m runtime start examples/runtime-plan.json --state demo.db
python -m runtime status --state demo.db
```

## Optional thumbnail text

- "See the fallback, not just the happy path"
- "3 attempts. 6/10 local credits. No API key."
- "A tiny orchestration runtime you can inspect"

See the [runtime README](../../runtime/README.md) for background runs, cooldowns, budgets, and recovery boundaries.
