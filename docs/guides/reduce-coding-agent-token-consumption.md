# How to Reduce Token Consumption in Coding Agents

Every coding-agent session pays for context, not just for the answer. Files re-read on each turn, long test logs, discarded plans, and duplicated subtasks all consume tokens before any code ships. The habits below work with OpenCode, Codex-style coding agents, and other tool-using assistants. They aim to reduce wasted work without skipping the checks that keep changes correct.

Adaptive Multi-Agent V3.1 is a 35-module OpenCode skill that guides this discipline. It does not enforce token limits, change provider billing, or compress context by itself.

## Start from a clean, scoped task

- **Use one session per task.** A new request inherits the previous conversation, tool output, and dead ends. Reusing a session for an unrelated bug is often the largest avoidable cost.
- **Point to files and symbols instead of pasting them.** "Read `src/importer.py` around `parse_row`" lets the agent load what it needs. Pasting a whole file or stack trace spends tokens even if the agent ignores most of it.
- **State the acceptance check.** "Fix quoted commas in CSV import; verify with `pytest tests/test_import.py -q`" gives a stopping condition. Vague requests invite extra exploration and speculative edits.

A compact prompt example:

```text
In `src/importer.py`, `parse_row` splits on every comma and breaks quoted fields.
Fix only that function. Do not refactor callers.
Acceptance: `pytest tests/test_import.py -q` passes for quoted commas and
missing columns. Summarize the changed lines and test output.
```

## Control what enters the context

1. **Summarize noisy output.** Ask the agent to report the failing test names and the first relevant traceback line rather than dumping thousands of log lines into the conversation.
2. **Load progressively.** Start with a directory listing or symbol search, then read only the matching files. Avoid re-reading unchanged files after every tool call.
3. **Keep worker briefs short.** If you delegate, give each worker the objective, its own file scope, relevant paths, constraints, and report format. Do not forward the full parent transcript.
4. **Stop looping on the same error.** Repeating an identical failed command or prompt is stagnation, not progress. Reassess the assumption or escalate with the evidence gathered so far.

## Right-size reasoning and delegation

Not every task needs maximum reasoning. Routine renames, formatting, and straightforward test updates can use minimal or low effort when the host supports an effort setting. Difficult debugging, architecture, security changes, and critical verification justify higher effort. For provider overload or tool mismatch, change the route or add the missing capability instead of simply raising reasoning effort.

Delegation is useful only when another agent adds independent work or review. A second agent costs its own input tokens and your integration time. Prefer a small team with non-overlapping file ownership, then have the lead inspect the diff and run the tests. Do not trust a worker's "done" claim as verification.

## Example: estimate the right effort band

The V3.1 rubric rates five factors from 0 to 4: complexity, uncertainty, dependencies, consequence, and verification difficulty. Their weights are 30, 25, 15, 20, and 10. The score is `round(weighted_sum / 4)`, mapped to minimal (0–19), low (20–39), medium (40–64), high (65–84), or maximum (85–100). Ratings `[1, 2, 1, 2, 1]` score 36, a low block for a simple local change. Ratings `[4, 4, 4, 4, 3]` score 98, a maximum band for coupled, hard-to-verify work.

## What the skill guides

- **Module 13 (context isolation):** give workers task-relevant material, not full transcripts. Where context utilization is observable, below 60% is normal; 60–80% means reduce accumulation; 80–90% means checkpoint and prepare compaction; above 90% means prioritize safe recovery.
- **Module 14 (semantic caching):** reuse verified work only when inputs, versions, dependencies, and relevant configuration match, and revalidate time-sensitive facts.
- **Module 15 / 15.1 (reasoning budget):** use the smallest effort that reliably meets the task, reassess after evidence changes, and use only verified host or model controls.
- **Modules 23–24 (memory and recovery):** keep concise project state with no secrets and checkpoint verified work so a failed attempt does not restart everything.

These are instructions for the lead agent, not automatic savings. OpenCode decides what context and effort controls are actually available.

## Try it

1. Pick one pending coding task and rewrite the prompt with a file scope, a constraint, and one testable acceptance check.
2. Ask the agent to read only the named files and return a short summary plus test output.
3. Check the usage recorded by your own host before and after. Compare accepted outcomes, not raw token totals alone.
4. Install the skill with `python scripts/install_skill.py` (Python 3.12+) and invoke `@adaptive-multi-agent` for an orchestrated task. Explore the [reasoning rubric](../../adaptive-multi-agent/references/adaptive-reasoning.md) and optional [scoring plugin](../../plugin/README.md), whose host registration is not verified by this repository's tests.

## Scope and limits

This guide makes no claim about a fixed percentage of token savings. Savings depend on your model, host, repository, and task mix. A shorter prompt can still increase total cost if it lacks a stopping condition or forces failed retries. The skill is advisory: it cannot enforce provider billing, token caps, or model changes. Measure your own runs and keep verification requirements intact.

More: [repository README](../../README.md) · [field guides](README.md) · [runtime preview](../../runtime/README.md).
