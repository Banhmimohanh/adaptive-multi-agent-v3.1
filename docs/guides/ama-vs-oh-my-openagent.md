# Adaptive Multi-Agent vs Oh My OpenAgent

Adaptive Multi-Agent V3.2 (AMA) is an OpenCode V2 skill with a 35-module policy and optional tooling for your existing agents and models. This guide compares it with Oh My OpenAgent's standalone distribution. AMA's separate [optional OMO integration guide](../../adaptive-multi-agent/references/omo-integration.md) applies to a compatible OMO runtime already installed in OpenCode.

Neither is inherently better. The right choice depends on whether you want to stay inside an existing OpenCode setup or adopt a larger, opinionated environment. OmO details below are based on its public README as of 2026-12-16; check upstream documentation before installing because the project moves quickly.

## At a glance

| Aspect | Adaptive Multi-Agent V3.2 (AMA) | Oh My OpenAgent (standalone) |
| --- | --- | --- |
| Packaging | Installable skill directory with `SKILL.md`, policy, references, templates | Standalone `omo` command distributed as a native binary or package |
| Installs into | OpenCode skills directory (project or global) | Own harness, running on `senpi`, a fork of `pi` |
| Providers and models | Uses the agents, subagents, models, and credentials you configure in OpenCode | Built-in model mixing and `/login` support for several subscriptions |
| Core workflow | Inspects tasks, decomposes, delegates by role, verifies evidence, recovers within limits | `ultrawork`/`ulw` prompts and graph-oriented multi-agent workflows |
| Memory | Optional project-state templates plus a separate local SQLite runtime preview | Git-repository markdown memory with a side agent |
| Built-in extras | Optional effort-scoring plugin; standalone deterministic runtime preview | Built-in skills, tools, prompt tuning, session tools, migration from OpenCode |
| Inference and billing | Skill does not run inference; runtime preview uses deterministic local adapters and local credits | Runs real models through configured subscriptions/providers |

## What AMA provides

AMA is installed from the repository root with Python 3.12+:

```bash
python scripts/install_skill.py --project ./existing-project
```

The target must be an existing project directory. The skill guides the lead agent through 35 modules: task decomposition, user-controlled model routing, recovery, adaptive reasoning effort, persistent state, quality gates, and final reporting. V3.1 adds the five-factor logical effort rubric. The optional OpenCode plugin exposes an `adaptive_reasoning_effort` tool that recommends a band from caller-supplied ratings; its pure scorer tests pass in CI, but actual host registration was not observed in the repository's isolated tests.

Two boundaries matter. First, AMA does not bundle providers, credentials, model subscriptions, subagents, or a standalone agent binary. It works with OpenCode's own agents and your configured models. Second, its local runtime preview is separate: it executes JSON plans with bounded fallback, a local credit budget, SQLite state, and substring quality gates using deterministic local `text` and `unavailable` adapters. It makes no inference calls and does not enforce provider billing.

## What OmO provides

According to its public README, OmO is "one `omo` command" running on senpi, its fork of pi. The install script is available at `https://get.omo.dev/install.sh` for shells and `https://get.omo.dev/install.ps1` for PowerShell. Package installs are available with `bun add -g --trust omo-ai` or `npm i -g omo-ai`; the package is `omo-ai`.

Its README highlights:

- `ultrawork` or `ulw` added to a prompt for a research, plan, execute, and verify workflow;
- "mass ulw" graph engineering and multi-model workflows;
- Kibitzer, a memory system stored as a git repository of markdown files, read by a small side model;
- model mixing and `/login` for Claude, ChatGPT, Kimi, and GLM subscriptions, plus commands such as `/thinking`, `/efforts`, and `/resume`;
- bundled skills and a migration path from the OpenCode edition (`omo setup`).

OmO is a large, actively developed distribution. Features and install channels can change; use its README and docs site as the source of truth.

## Which should you choose?

Choose AMA if you already use OpenCode, want to keep your current provider setup and credentials, and want an inspectable, lightweight policy for how the lead delegates, verifies, and recovers. It is also a good fit if you want to read all the rules and templates before adopting them. Keep in mind that it is guidance, not a new runtime.

Choose OmO if you want a more turnkey standalone coding agent with its own harness, built-in memory, model subscription sign-in, and high-intensity workflow keywords, and you are comfortable adopting a new tool and its configuration. Review its data handling and account requirements before connecting subscriptions.

You can also evaluate both on the same tasks using the protocol in [the benchmark guide](single-agent-vs-multi-agent-benchmark.md). Do not rely on star counts or demos to decide.

## Try it

For AMA, from the repository clone:

```bash
python scripts/install_skill.py --project ./existing-project
python examples/demo.py
python -m runtime start examples/runtime-plan.json --state demo.db
```

Then open that project in OpenCode and invoke `@adaptive-multi-agent` with a bounded task. The demo validates the packaged skill and installer locally; the runtime example needs no API key.

For OmO, follow the current installation instructions at <https://omo.dev/docs/install> and the project README at <https://github.com/code-yeongyu/oh-my-openagent>. Verify the command paths and migration steps in its docs, especially if you already have an OpenCode configuration.

## Limits

AMA's skill is advisory: host support, permissions, model routing, and real error signals determine what actually happens. Its plugin loading is not verified by the repository's tests, and the runtime preview is not a real-model runtime. OmO is an independent project with no affiliation or endorsement claimed here; this comparison cannot cover every feature or future release. Neither tool replaces your responsibility to verify code, protect secrets, and check provider costs and data terms.

More: [AMA README](../../README.md) · [plugin](../../plugin/README.md) · [runtime preview](../../runtime/README.md) · [field guides](README.md).
