# Field guides for coding-agent orchestration

Practical, evidence-first guides for developers using OpenCode and coding agents. Each guide separates what Adaptive Multi-Agent V3.2 actually does from what depends on OpenCode, your configured models, or your own measurements.

## Start here

| Topic | Guide |
| --- | --- |
| Spend fewer tokens without weakening verification | [Reduce coding-agent token consumption](reduce-coding-agent-token-consumption.md) |
| Move from one agent to role-based delegation | [Turn OpenCode into a multi-agent system](turn-opencode-into-multi-agent-system.md) |
| Route bounded work to low-cost or free routes | [Using free AI models as autonomous workers](free-models-as-autonomous-workers.md) |
| Handle a failing Gemini route without losing work | [Automatic recovery when Gemini API fails](automatic-recovery-gemini-api-fails.md) |
| Choose reasoning effort per task instead of globally | [Adaptive reasoning effort for coding agents](adaptive-reasoning-effort.md) |
| Measure single-agent and multi-agent work fairly | [Single agent vs multi-agent benchmark](single-agent-vs-multi-agent-benchmark.md) |
| Keep useful state across sessions and restarts | [Building persistent memory for OpenCode](persistent-memory-for-opencode.md) |
| Choose between a lightweight skill and a full harness | [AMA vs Oh My OpenAgent](ama-vs-oh-my-openagent.md) |

Also included: a [45–60 second demo recording script](demo-recording-script.md) for a short terminal GIF or YouTube Short using only local commands.

## Verify claims yourself

- Install the skill with `python scripts/install_skill.py` from the repository root (Python 3.12+). Add `--project PATH` for an existing project directory.
- Run `python examples/demo.py` to validate the shipped ZIP and test the installer in a temporary project.
- Run the deterministic runtime preview with `python -m runtime start examples/runtime-plan.json --state demo.db` and inspect it with `python -m runtime status --state demo.db`.
- Run the package benchmark with `python scripts/benchmark_package.py --runs 15`. It measures local package handling only, not model quality or provider cost.

Repository: [Banhmimohanh/adaptive-multi-agent-v3.2-omo](https://github.com/Banhmimohanh/adaptive-multi-agent-v3.2-omo) · [Wiki](https://github.com/Banhmimohanh/adaptive-multi-agent-v3.2-omo/wiki) · [Releases](https://github.com/Banhmimohanh/adaptive-multi-agent-v3.2-omo/releases) (current: v3.2, `adaptive-multi-agent-v3.2-omo.zip`)
