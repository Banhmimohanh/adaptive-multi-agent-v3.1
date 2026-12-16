# Turn OpenCode into a Multi-Agent System

You do not need a new agent binary to run multi-agent workflows in OpenCode. OpenCode already supports configured agents, subagents, tools, permissions, and skills. Adaptive Multi-Agent V3.1 adds a 35-module orchestration policy that tells the lead agent when to split work, how to brief workers, how to check evidence, and when to stop.

The important distinction: the skill is guidance for the lead, not an executable scheduler. It does not create subagents, add providers, store API keys, or enforce model switching. Those capabilities come from your OpenCode setup. The skill only works as far as the host exposes and permits them.

## What changes when the skill is active

The lead agent still owns the user request and final answer. Orchestration adds structure around that work:

- **Decompose before acting.** Identify independent parts, dependencies, file ownership, and acceptance checks. Run work directly when delegation adds no value.
- **Use role-based routing.** The lead chooses the least expensive authorized model that can satisfy each role's capability, tool, cost, and quota requirements. Temporary fallback must not silently replace your preferred model or locked lead model.
- **Keep worker context isolated.** Each worker receives the objective, relevant paths and artifacts, constraints, and report format, not the whole parent transcript.
- **Require evidence.** A worker's report is a claim until the lead inspects files, diffs, test output, or other observable results.
- **Bound recovery.** Classify errors, respect cooldowns, preserve verified work, and retry only the unfinished part within existing budgets.

The V3.1 advisory policy suggests conservative defaults: at most 4 concurrent workers, delegation depth 2, 2 attempts per route, 3 fallback routes per task, 3 improvement rounds, and 3 replanning rounds. These are project defaults for the lead to apply when compatible with your explicit instructions and host limits; they are not enforced by OpenCode.

## Install and try a delegation prompt

From a clone of this repository with Python 3.12+:

```bash
python scripts/install_skill.py --project ./existing-project
```

The target must be an existing project directory. The installer places the skill at `<project>/.opencode/skills/adaptive-multi-agent/SKILL.md`. Without `--project`, it installs to your OpenCode user skills directory. The installer preserves an existing installation. You can also copy the `adaptive-multi-agent/` folder from the release ZIP manually.

Then open the project in OpenCode and give the lead a task with separable, read-only parts. This example is adapted from the repository's [examples guide](../../examples/README.md):

```text
@adaptive-multi-agent Inspect the CSV import feature in this project.
Delegate review of the input format and review of existing tests as independent
read-only tasks. Compare the reports with the code. Propose one change with
acceptance checks for valid, missing-column and malformed input. Keep my active
model and wait before making any external changes.
```

This prompt exercises decomposition, explicit scope, evidence checking, and a stop before external changes. It assumes your OpenCode project has suitable subagents or configured agents and read-only tools; adjust the roles and permissions to match your installation. The skill itself does not add a scorer call here. Scoring is a separate optional plugin.

## Where the local runtime preview fits

The repository also includes a standalone Python runtime preview in `runtime/`. It demonstrates bounded fallback, routing by declared role and cost, local credit accounting, and SQLite recovery with deterministic local adapters. It is separate from the OpenCode skill and does not call a model provider. Run it from the repository root with a fresh database:

```bash
python -m runtime start examples/runtime-plan.json --state demo.db
python -m runtime status --state demo.db
```

In the example, `worker-unavailable` fails transiently (1 local credit), `worker-text` completes the draft task (2 credits), and `reviewer-1` completes the review task (3 credits): 3 attempts and 6 of 10 local credits. The "models" are route labels, and credits are local accounting units, not provider billing. Real inference needs a separate integration.

## Limits and common misunderstandings

- **No automatic team creation.** If your host has no usable subagents or configured agents, the skill cannot conjure them. You must set them up according to OpenCode documentation and your provider accounts.
- **No background daemon.** The skill does not continuously monitor providers. It guides the lead during the current session using whatever error signals the host exposes.
- **No billing guarantee.** The skill cannot enforce provider spending, and the runtime's local credit cap applies only to its own plan and adapters.
- **No guaranteed parallelism.** Independent tasks run concurrently only when the host supports it and permissions allow. Otherwise the lead works sequentially.
- **Not a substitute for verification.** Worker reports must still be checked against files and tests.

## Try it

1. Install the skill into an existing project you control with `python scripts/install_skill.py --project PATH`.
2. Run the CSV prompt or rewrite it for two genuinely independent read-only reviews in your codebase.
3. Ask the lead to report which agents it actually used, what each returned, and what the lead verified directly.
4. If you want to inspect deterministic fallback mechanics without any API key, run the runtime example with a new database name and check the attempts list with `status`.

## Further reading

See the [project design overview](../../docs/project-overview.md), [examples](../../examples/README.md), [advisory policy](../../adaptive-multi-agent/policy.json), [runtime preview](../../runtime/README.md), and [repository README](../../README.md). More guides are indexed in the [field guides](README.md).
