<p align="center"><img src="docs/assets/logo-community.svg" width="88" alt="AMA logo"></p>

![AMA — Adaptive Multi-Agent](docs/assets/banner-community.svg)

# AMA — Adaptive Multi-Agent

**One orchestrator. Many agents. Smarter execution.**

An OpenCode V2 skill that helps a lead agent split work, select suitable workers,
recover within agreed limits, and verify results. **V3.1.1 Community Edition is
a release candidate.** Its 35 V3.1 orchestration modules remain unchanged.

[![Latest published release](https://img.shields.io/github/v/release/Banhmimohanh/adaptive-multi-agent-v3.1)](https://github.com/Banhmimohanh/adaptive-multi-agent-v3.1/releases)
[![License status](https://img.shields.io/badge/license-owner%20approval%20pending-lightgrey)](docs/license-proposal.md)
[![CI](https://github.com/Banhmimohanh/adaptive-multi-agent-v3.1/actions/workflows/community.yml/badge.svg)](https://github.com/Banhmimohanh/adaptive-multi-agent-v3.1/actions/workflows/community.yml)
[![Stars](https://img.shields.io/github/stars/Banhmimohanh/adaptive-multi-agent-v3.1)](https://github.com/Banhmimohanh/adaptive-multi-agent-v3.1/stargazers)
[![Forks](https://img.shields.io/github/forks/Banhmimohanh/adaptive-multi-agent-v3.1)](https://github.com/Banhmimohanh/adaptive-multi-agent-v3.1/forks)
[![Issues](https://img.shields.io/github/issues/Banhmimohanh/adaptive-multi-agent-v3.1)](https://github.com/Banhmimohanh/adaptive-multi-agent-v3.1/issues)
[![Pull requests](https://img.shields.io/github/issues-pr/Banhmimohanh/adaptive-multi-agent-v3.1)](https://github.com/Banhmimohanh/adaptive-multi-agent-v3.1/pulls)

[Tiếng Việt](README.vi.md) · [Documentation](docs/README.md) ·
[Discussions](https://github.com/Banhmimohanh/adaptive-multi-agent-v3.1/discussions) ·
[Contributing](CONTRIBUTING.md)

**[Website hướng dẫn / Interactive usage guide](https://banhmimohanh.github.io/adaptive-multi-agent-v3.1/)**
— Vietnamese/English installation steps, copyable prompts, execution modes and
an interactive reasoning-effort calculator.

## Start in one minute

With Git, Python 3.12+ and OpenCode V2 installed:

```sh
git clone https://github.com/Banhmimohanh/adaptive-multi-agent-v3.1.git
cd adaptive-multi-agent-v3.1
# Until merged, use the community/v3.1.1 review branch when available.
python scripts/build_release.py
python scripts/install_skill.py --archive dist/adaptive-multi-agent-v3.1.1.zip --project .
python scripts/doctor.py --project .
```

Then ask OpenCode:

> @adaptive-multi-agent Use STANDARD mode to inspect this project. Delegate two
> independent read-only investigations if supported. Keep my main model locked,
> use authorized free workers, and verify findings against files before reporting.

Omit `--project .` for global installation. On Linux/macOS use `python3`.
PowerShell and POSIX shell wrappers, safe updates, uninstall, backups and manual
installation are covered in [installation](docs/installation.md). Install on the
machine running the OpenCode server. Existing configurations are preserved.

## What AMA provides

| Feature | Behavior |
| --- | --- |
| Adaptive team size | QUICK for direct small work; STANDARD/DEEP/SWARM when delegation helps |
| Model routing and fallback | Select available, authorized routes; preserve user preferences |
| Adaptive Reasoning Effort | Five ratings → weighted 0–100 score → logical effort band |
| Persistent memory | Project checkpoints, decisions, tasks and recovery templates |
| Budget and context discipline | Bounded retries, selective loading, compact reports, verify before delivery |
| Community tooling | Offline installer, doctor, policy validation, profiles and reproducible ZIP builds |

The skill supplies **advisory instructions**. Actual agents, model calls,
parallel execution, permission enforcement and billing controls come from the
host. The [optional scorer plugin](plugin/README.md) computes recommendations;
the [separate local runtime preview](runtime/README.md) executes serial local
adapters with SQLite recovery and integer credits. Neither is a complete provider
orchestration engine. See [compatibility and tested platforms](docs/compatibility.md).

## Architecture

```mermaid
flowchart LR
  U[User task and authorization] --> L[Host lead + AMA skill]
  L --> D[Direct tools for small tasks]
  L --> W[Scoped native workers when useful]
  W --> V[Verify code, tests and sources]
  D --> V
  V --> C[Checkpoint and deliver]
```

Read the [architecture and future Runtime Edition proposal](docs/architecture.md).

## Configuration and reasoning

The shipped [policy](adaptive-multi-agent/policy.json) is advisory JSON, not native
OpenCode configuration. It defaults to four workers, delegation depth two, a
locked main model, free-model preference and no unapproved new charges.

```sh
python scripts/validate_policy.py
python scripts/configure_policy.py adaptive-multi-agent/policy.json --profile examples/profiles/cost-saving.json --output candidate-policy.json
```

Review the candidate before applying it. Nine optional profiles and every default
are explained in [configuration](docs/configuration.md). Providers and models
are discovered from the host; there is no universal compatibility claim.

Adaptive Reasoning Effort weights complexity/uncertainty/dependencies/consequence/
verification difficulty at 30/25/15/20/10. Each rating is 0–4; scores select
minimal, low, medium, high or maximum. Logical bands map only to verified native
controls. If unavailable, keep the effective default. See the
[full reasoning reference](adaptive-multi-agent/references/adaptive-reasoning.md).

## Examples and validation

```sh
python examples/demo.py
python examples/community_demo.py
python scripts/validate_package.py
python -m unittest discover -s tests
node --test plugin/score.test.mjs
python scripts/check_repository.py
```

The [examples](examples/README.md) distinguish runnable offline demos from prompt
recipes. QUICK, STANDARD, SWARM, fallback, checkpoints, review, research and
context isolation are covered in [task recipes](examples/workflows.md).

Practical [field guides](docs/guides/README.md) cover token discipline, routing,
failure recovery, reasoning effort, benchmarking, persistent memory and an honest
AMA vs Oh My OpenAgent comparison. Historical distributions remain at
[v3.1](https://github.com/Banhmimohanh/adaptive-multi-agent-v3.1/releases/tag/v3.1)
and [v3.0](https://github.com/Banhmimohanh/adaptive-multi-agent-v3.1/releases/tag/v3.0).
The existing OCI artifact is `ghcr.io/banhmimohanh/adaptive-multi-agent-v3.1:v3.1`.

## Security, privacy and current limits

- Keep credentials and task state out of Git, prompts and public reports.
- Verify untrusted worker output; the skill is not a sandbox or invoice cap.
- Offline demos use no inference calls. Provider prices, quota and reasoning
  controls require host-specific checks. Unknown usage is not zero cost.
- Cross-platform CI is configured; local test results are recorded separately
  from pending hosted CI and plugin integration checks.
- No measured token savings, quality advantage or cross-system benchmark claim.
  See the [benchmark protocol](benchmarks/PROTOCOL.md) and [security model](docs/security-model.md).

## FAQ

**Does this install models or agents?** No. It guides existing host tools and
reports missing capabilities. **Does SWARM guarantee parallelism?** Only when
the host supports it. **Where does memory live?** Per project under
`.opencode/orchestration-state/`; immutable templates stay in the skill.
**Can I keep V3.1?** Yes; the original ZIP, module bodies, policy fields, runtime
and plugin are preserved. See [migration and release notes](docs/release-v3.1.1.md).
**Why no MIT badge?** A new license requires owner approval; the
[MIT proposal](docs/license-proposal.md) is unadopted.

## Community and direction

[Roadmap](ROADMAP.md) proposes V3.2 developer experience, V3.3 observability,
V4 native runtime and V5 extensions. These are plans, not completed features.
[Support](SUPPORT.md) · [Governance](GOVERNANCE.md) ·
[Code of conduct](CODE_OF_CONDUCT.md) · [Private security reports](SECURITY.md).

The project seeks an open-source community, but **no project license has yet
been adopted**. Do not assume redistribution or contribution licensing rights.
Branding and the [rename/launch plan](docs/community-launch.md) remain subject
to naming checks and owner decisions. Versions use tags/releases; the live
repository has not been renamed and V3.1.1 has not been published.
