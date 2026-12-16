# Optional OpenCode V2 reasoning effort plugin

`adaptive_reasoning_effort` recommends a logical effort band from five caller-supplied task ratings using the [V3.1 rubric](../adaptive-multi-agent/references/adaptive-reasoning.md).

## Enable for this project

With this repository open as the active OpenCode V2 project, add `./plugin` to the `plugins` array in the repository-root `opencode.json` or `opencode.jsonc`:

```json
{
  "$schema": "https://opencode.ai/config.json",
  "plugins": ["./plugin"]
}
```

The path is relative to the config file. OpenCode loads `plugin/index.ts` as the server entry point. See [OpenCode's plugin loading docs](https://opencode.ai/docs/build/plugins#load) and [server tool API](https://opencode.ai/docs/build/plugins/server#tools).

## Example

Call `adaptive_reasoning_effort` with these arguments:

```json
{
  "complexity": 2,
  "uncertainty": 2,
  "dependencies": 2,
  "consequence": 2,
  "verification_difficulty": 2,
  "critical": false
}
```

Result: `Recommended logical effort: medium (score 50/100; advisory only).`

Ratings are integers from 0 to 4. `critical` is optional; `true` raises the recommendation to at least `high` while preserving the score. The tool uses the shipped V3.1 defaults and only reports a recommendation. It does not assess the task itself, read credentials or policy overrides, map bands to model settings, change models or configuration, or execute agents.

## Test the scorer

From the repository root, using Node.js without any external test dependencies:

```sh
node --test plugin/score.test.mjs
```
