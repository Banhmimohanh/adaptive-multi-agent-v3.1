# Advisory policy and profiles

`adaptive-multi-agent/policy.json` is the canonical default policy. It is **not**
native `opencode.json`. The schema permits extension fields for compatibility;
the semantic validator enforces core types, bands and weights. The shipped V3.1
fields and default values are unchanged. Defaults are also recorded in
`schemas/policy.schema.json`; `null` budget grants no new spending authority.

| Defaults | Value |
| --- | --- |
| Mode / concurrency / delegation depth | auto / 4 / 2 |
| Retries per route / fallback routes | 2 / 3 |
| Improvement / replanning iterations | 3 / 3 |
| Cooldown / checkpoint | 120 seconds / 80% |
| Prefer free / lock main / critical independent review | true / true / true |
| Additional paid budget / unapproved charges | null / false |
| State directory | .opencode/orchestration-state |
| Adaptive reasoning | enabled, auto; weights 30/25/15/20/10 |
| Bands | 0–19 minimal; 20–39 low; 40–64 medium; 65–84 high; 85–100 maximum |
| Critical floor / effort escalations / reassessments | high / 1 / 2 |

The remaining compatibility switches, empty override registries and token-budget
defaults are documented inline by the schema's `default` values and the
[reasoning reference](../adaptive-multi-agent/references/adaptive-reasoning.md).
Use verified native controls only. Recommendations do not change model effort.

```sh
python scripts/validate_policy.py
# Development-only JSON Schema validation:
python -m pip install -r requirements-dev.txt
python scripts/validate_policy.py --schema
# Create a separate candidate; source and user settings remain unchanged:
python scripts/configure_policy.py adaptive-multi-agent/policy.json --profile examples/profiles/cost-saving.json --output candidate-policy.json
```

Nine optional override profiles: minimal, balanced, performance, cost-saving,
free-models-only, high-autonomy, research, software-development, security-review.
They are proposals applied only by an explicit command and manual review. Some
profiles intentionally share the current defaults; none grants extra permissions.
`free-models-only` is a prompt-level constraint; this skill cannot enforce provider
billing. Confirm actual prices and host enforcement before dispatch.

Migration fills missing defaults recursively and preserves existing values and
unknown fields. Invalid existing core values cause a failure. The output is
created exclusively and will not replace an existing file. Compare it with the
input before deliberately applying it to an installed skill.
