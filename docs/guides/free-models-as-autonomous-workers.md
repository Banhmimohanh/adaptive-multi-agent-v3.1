# Using Free AI Models as Autonomous Workers

Free-tier models can handle useful parts of a coding workflow, but "free" describes a price tier, not a capability guarantee. A realistic setup routes bounded, low-risk work to zero-cost or low-cost routes and keeps consequential implementation and final verification on models you trust and are authorized to use.

Adaptive Multi-Agent V3.1 is an OpenCode skill that guides this routing policy. **It does not supply free models, credentials, or provider quotas.** You must configure the route in OpenCode, verify its current pricing and limits, and decide what work it may perform.

## What the advisory policy says

The shipped [policy](../../adaptive-multi-agent/policy.json) sets:

```json
"prefer_free_models": true,
"allow_unapproved_new_charges": false
```

`prefer_free_models` tells the lead to prefer an authorized free or lowest-cost capable route when the task allows it. It does not override quality requirements or a locked lead model. `allow_unapproved_new_charges: false` means unknown paid usage is not pre-approved. If no authorized route exists that meets the task, the lead should report the constraint or ask rather than silently spend. Both settings are advisory defaults for the skill, not provider-enforced billing controls.

## A practical architecture

### 1. Classify tasks by risk and required tools

| Work type | Examples | Suitable for a free route? |
| --- | --- | --- |
| Read-only survey | List files, locate definitions, summarize a module | Often, if tools and context fit |
| Extraction and formatting | Convert notes to a table, draft commit text | Often, with a deterministic check |
| Bounded test generation | Propose tests for one function | Sometimes, but the lead must run and review them |
| Multi-file implementation | Refactor modules, change schemas | Only with tight scope and a capable reviewer |
| Critical verification | Security review, release approval | Keep on a capable authorized model |

Test tool calling, instruction following, and structured output on the candidate model before trusting it. A model that writes fluent text but cannot call tools reliably is a poor coding worker.

### 2. Keep the scope bounded and permissions small

Give the free route a single deliverable and clear file or read-only scope. Do not give a free worker destructive, irreversible, or credential-bearing permissions. Prefer tasks whose output can be checked mechanically: a diff the lead reads, a summary checked against source files, or tests the lead runs.

A natural-language brief to the skill is enough; there are no special `--role` or `--budget` flags:

```text
@adaptive-multi-agent Use my authorized free model, if configured and suitable,
for a read-only survey only. Inspect docs/ and list any documentation that
references a removed command. Return a table of file, line, and quote.
Do not edit files or call external services. Verify the table before reporting.
```

The skill cannot silently switch to a free model that is not configured in OpenCode. You must set that model up, confirm per-task permissions, and tell the lead which routes are authorized.

### 3. Separate production from verification

Use the free worker for the first pass only when its output is cheap to verify. A capable authorized model or the lead should inspect the result, run tests, and own the final answer. If a free worker repeatedly makes the same mistake, log the observation and stop routing that class of task to it. Do not lower acceptance criteria to keep costs at zero.

### 4. Bound retries, time, and quotas

Keep retries and fallback routes limited. Respect rate limits and reset times; do not rotate accounts or keys to bypass quotas. If a provider returns 429, timeouts, or an exhausted quota, cool down or choose another authorized route. Preserve completed work so a fallback does not repeat finished tasks.

If you want to inspect deterministic budget and fallback mechanics without any provider, run the separate [runtime preview](../../runtime/README.md):

```bash
python -m runtime start examples/runtime-plan.json --state demo.db
python -m runtime status --state demo.db
```

It records 3 attempts for 6 of 10 **local** credits using local adapters. It does not call a real model, and its credits are not provider billing.

## Try it

1. List the models you have actually configured in OpenCode and mark which are free or pre-approved. Check current price, quota, tool support, and data-use terms with the provider.
2. Pick one read-only task in your project and write its acceptance check before assigning it.
3. Run it with the prompt above, then verify the output yourself and review reported usage.
4. Try a second run with your normal capable model and compare accepted results, total calls, and any measurable cost. Reuse the free route only where it consistently passes.

## Limits and risks

- **Free tiers change.** Rate limits, model availability, context limits, and trial allowances can change without notice. The repository does not guarantee any third-party model is currently free or available.
- **Free is not unlimited or risk-free.** Providers may log inputs or train on data depending on the tier. Do not send confidential code or personal data to a free route without checking terms and obtaining authorization.
- **The skill does not validate prices.** It relies on the model information and permissions exposed by your host and on your authorization. It cannot enforce external provider billing.
- **No built-in free workers.** The runtime preview's `text` handler returns its input locally and its built-in adapters are deterministic; it is a demonstration, not a free inference service.
- **Quality is task-specific.** One good summary does not prove a model is safe for code generation or review.

More: [repository README](../../README.md) · [field guides](README.md) · [policy](../../adaptive-multi-agent/policy.json) · [examples](../../examples/README.md).
