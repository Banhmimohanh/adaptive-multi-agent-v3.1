# Run the local demo

From the repository root, with Python 3.12 or newer:

```bash
python examples/demo.py
```

The demo validates the shipped ZIP, makes a disposable OpenCode project and invokes the same installer used in the README. It checks that the skill entry point is byte-for-byte identical to the one in the ZIP. The temporary project is removed when the command finishes.

## Try the orchestration workflow in OpenCode

Install the skill in a project you control, then give OpenCode a concrete task:

> @adaptive-multi-agent Inspect the CSV import feature in this project. Delegate review of the input format and review of existing tests as independent read-only tasks. Compare the reports with the code. Propose one change with acceptance checks for valid, missing-column and malformed input. Keep my active model and wait before making any external changes.

This example exercises task decomposition and evidence checking when the host has subagents configured. For a deterministic recommendation on supplied ratings, try the [optional scoring plugin](../plugin/README.md).
