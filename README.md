![Adaptive Multi-Agent V3.2](docs/assets/banner.svg)

# Adaptive Multi-Agent V3.2

**An OpenCode V2 skill for coordinating multiple AI agents.** Divide work into verifiable tasks, choose models by role, recover from failures within agreed limits, and check results before delivery.

[![Validate package](https://github.com/Banhmimohanh/adaptive-multi-agent-v3.2-omo/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/Banhmimohanh/adaptive-multi-agent-v3.2-omo/actions/workflows/validate.yml)

[Tiếng Việt](README.vi.md) · [Documentation site](https://banhmimohanh.github.io/adaptive-multi-agent-v3.2-omo/) · [Wiki](https://github.com/Banhmimohanh/adaptive-multi-agent-v3.2-omo/wiki) · [Releases](https://github.com/Banhmimohanh/adaptive-multi-agent-v3.2-omo/releases) · [Roadmap](ROADMAP.md) · [Discussions](https://github.com/Banhmimohanh/adaptive-multi-agent-v3.2-omo/discussions)

## Project direction

Multi-step work is easier to review when each agent has a clear deliverable, file scope and acceptance check. This project gives the lead agent a repeatable way to divide work, respect model and budget choices, recover from checkpoints, and report what it verified. Run a small task directly; delegate only when another agent would add useful independent work or review.

| Capability | What the skill guides |
| --- | --- |
| Task decomposition | Identify dependencies, assign file ownership and run independent work in parallel where supported. |
| Model selection | Use configured providers and choose a model suited to each role and the user's budget. Keep temporary fallback separate from preferred settings. |
| Adaptive reasoning | Rate five task factors on a 0–4 scale and translate a weighted score into one of five logical effort bands. |
| Bounded recovery | Checkpoint useful work, classify errors, honor provider limits and retry only the unfinished part. |
| Evidence and memory | Verify reports against files, test results or other observable outputs. Keep project state concise and free of secrets. |

**V3.2** keeps all 35 modules and the Adaptive Reasoning Effort rubric introduced in V3.1. It adds an [optional OMO integration guide](adaptive-multi-agent/references/omo-integration.md) for OpenCode setups with a compatible OMO runtime. OMO is installed separately; dispatch through OMO has not been tested for this release. See the [Vietnamese design overview](docs/project-overview.md), [reasoning rubric](adaptive-multi-agent/references/adaptive-reasoning.md), and [changelog](adaptive-multi-agent/CHANGELOG.md).

## Quick start

With this repository cloned and Python 3.12+, install in one command from its root:

```bash
python scripts/install_skill.py
```

Add `--project PATH` to install in an existing project's `.opencode/skills` directory. The installer preserves an existing installation. Otherwise, download and extract the [V3.2 ZIP](https://github.com/Banhmimohanh/adaptive-multi-agent-v3.2-omo/releases/download/v3.2/adaptive-multi-agent-v3.2-omo.zip), then copy the complete `adaptive-multi-agent/` directory:

| Scope | Resulting file |
| --- | --- |
| Project | `<project>/.opencode/skills/adaptive-multi-agent/SKILL.md` |
| Global | `~/.config/opencode/skills/adaptive-multi-agent/SKILL.md` |
| Global with `XDG_CONFIG_HOME` | `$XDG_CONFIG_HOME/opencode/skills/adaptive-multi-agent/SKILL.md` |

On Windows, `~` is the user's home directory. Install where the OpenCode server is running. Then try this prompt:

> @adaptive-multi-agent Inspect the available agents and models. Use STANDARD mode to investigate two independent parts of this task. Keep my main model and verify the results with files or tests before reporting completion.

See the official [OpenCode skill guide](https://opencode.ai/docs/skills) for discovery and permissions.

## Demo, plugin and benchmark

```bash
python examples/demo.py
python scripts/benchmark_package.py
```

The [demo](examples/README.md) validates the actual ZIP and installs the skill into a temporary project. It runs locally without model calls. The [benchmark](benchmarks/README.md) measures that package validation and installation workflow; it does not measure LLM quality or provider speed.

The optional [OpenCode runtime plugin](plugin/README.md) adds a callable tool, `adaptive_reasoning_effort`, that computes a recommendation from supplied ratings. The plugin is enabled separately from the skill and leaves model settings, agent configuration, and provider connections unchanged.

The separate [local runtime preview](runtime/README.md) executes a JSON plan with bounded fallback, a credit budget, SQLite checkpoints, and output quality gates. Try it with `python -m runtime start examples/runtime-plan.json --state demo.db`. The example uses local adapters with no inference calls.

Practical [field guides](docs/guides/README.md) cover token discipline, multi-agent workflows, free-route routing, failure recovery, reasoning effort, benchmarking, persistent memory, and an honest AMA vs Oh My OpenAgent comparison.

## Distribution

[Release v3.2](https://github.com/Banhmimohanh/adaptive-multi-agent-v3.2-omo/releases/tag/v3.2) has the current ZIP (`adaptive-multi-agent-v3.2-omo.zip`). [Release v3.1](https://github.com/Banhmimohanh/adaptive-multi-agent-v3.2-omo/releases/tag/v3.1) and [release v3.0](https://github.com/Banhmimohanh/adaptive-multi-agent-v3.2-omo/releases/tag/v3.0) are preserved as historical archives. The GHCR workflow distributes the V3.2 ZIP as a versioned OCI artifact:

```bash
oras pull ghcr.io/banhmimohanh/adaptive-multi-agent-v3.1:v3.2
```

## Repository guide

| Location | Contents |
| --- | --- |
| [`adaptive-multi-agent/`](adaptive-multi-agent/) | Installable skill, advisory policy, references and templates. |
| [`plugin/`](plugin/) | Optional V2 server tool and scoring tests. |
| [`runtime/`](runtime/) | Standalone runner and recovery instructions for local plans. |
| [`scripts/`](scripts/) | Installer, package validator and reproducible benchmark. |
| [`examples/`](examples/) | Runnable installation demo and an example prompt. |
| [`docs/`](docs/) | Project design and static documentation site. |
| [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Code of conduct](CODE_OF_CONDUCT.md) | Ways to participate and report problems. |

## Verify changes

```bash
python scripts/validate_package.py
python -m unittest discover -s tests
node --test plugin/score.test.mjs
```

[CI](.github/workflows/validate.yml) checks that the skill source matches the ZIP, exercises the installer, and tests the effort scorer against the shipped policy. Actual scheduling, model changes, accounting, and background recovery depend on host support and user permissions.
