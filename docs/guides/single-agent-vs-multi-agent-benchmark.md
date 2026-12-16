# Single-Agent vs Multi-Agent: A Practical Benchmark Guide

Does delegating work to multiple agents actually improve results, or does it just spend more calls? A credible answer requires a controlled comparison, objective acceptance checks, and honest reporting of cost.

This repository does **not** publish a benchmark of model quality or multi-agent task performance, and it does not include a command that runs tasks against models. The built-in script (`python scripts/benchmark_package.py --runs 15`) measures only local package handling: on Windows AMD64 with Python 3.12.16, validating the source and ZIP had a median of 172.9 ms (p95 216.9 ms), and installing into a fresh project had a median of 633.7 ms (p95 798.3 ms). The runtime preview is a deterministic local demo with local adapters (3 attempts, 6 of 10 local credits in the example), not an LLM benchmark. Any comparison of agent workflows must be run by you.

## 1. Define tasks with objective checks

Choose 3–7 tasks representative of real work: a bug fix with a failing test, a refactor checked by a test suite and lint, a data transformation checked against expected output, or a report checked for required facts. Each task needs an acceptance check that someone else can run.

Avoid tasks judged only by "feels better." If human review is required, use a pre-written rubric and, where possible, reviewers blind to the condition.

## 2. Keep conditions comparable

| Variable | Why it matters | What to do |
| --- | --- | --- |
| Model access | Capability and speed differ by model | Use the same allowed model pool for both, or report the exact models used per run |
| Prompt and context | Wording changes behaviour | Give the same task brief and starting files |
| Tools and permissions | More tools widen what the agent can do | Keep the same tool set and sandbox limits |
| Budget and turn cap | More retries can look like more capability | Hold a common cap, or report actual usage and explain the difference |
| Environment | Flaky setup affects timing | Same hardware, dependencies, and test data |
| Attempts | Variance is large in small samples | Run each task and condition at least 3 times, more if feasible |

Decide in advance whether you are comparing **equal budgets** (does multi-agent spend the same budget more effectively?) or **equal single-call model settings** (what does team structure cost in total?). They answer different questions.

## 3. Define the two conditions

**Single-agent baseline:** one agent receives the task, explores, edits, runs checks, and stops. Record what it used; do not silently give it extra rounds merely to make the comparison fair after the fact.

**Multi-agent policy:** a lead decomposes the task, assigns explicit roles and file ownership, and routes independent work or review to other agents when available. For example, one worker edits the module while a separate reviewer checks tests or compatibility. The lead remains accountable for final verification.

With Adaptive Multi-Agent V3.1, both conditions can run in OpenCode. For the single-agent condition, ask for direct completion. For the multi-agent condition, install the skill with `python scripts/install_skill.py` and invoke it with a bounded prompt:

```text
@adaptive-multi-agent Use up to two workers for independent read-only review
of the parser and the tests. Do not give both workers the same file scope.
Then implement the smallest fix, run the acceptance checks yourself, and report
actual agents used, attempts, errors, and verified results. Keep my model.
```

The skill supplies policy guidance, not a benchmark runner or guaranteed parallelism. If your host lacks usable subagents, record that and run a sequential or single-agent condition instead of pretending a team ran.

## 4. Measure what matters

For every run, record:

- acceptance check result (pass or fail) and the exact check command;
- end-to-end wall-clock time;
- token usage, API cost, or local credits if your host reports them, labelled with source;
- number of calls/attempts, retries, and fallback routes;
- infrastructure failures versus task failures;
- final diff or artifact hash and notes.

Report medians and the full range or quantiles. With 3–5 repetitions, percentiles are rough; show every raw run so readers can judge uncertainty. Do not invent token savings, quality gains, or timings.

Suggested raw-data columns:

```csv
run_id,task,condition,model_pool,attempts,accepted,wall_ms,tokens_in,tokens_out,reported_cost,error_class,notes
```

Suggested summary table:

```markdown
| Task | Condition | Accepted (n/N) | Median wall ms | Attempts (median) | Reported cost | Failures |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| T1 | Single |  |  |  |  |  |
| T1 | Multi |  |  |  |  |  |
| T2 | Single |  |  |  |  |  |
| T2 | Multi |  |  |  |  |  |
```

## 5. Pre-register and report honestly

Before collecting data, write one or two hypotheses, such as "the reviewer will catch at least one acceptance failure on tasks with unclear requirements" or "coordination overhead will increase wall time on small tasks." Then report contrary results too.

Disclose all excluded runs and why. Separate provider outages from incorrect answers. Avoid claiming a universal winner from one repository or one model. Results depend on models, prompts, tools, budget, task mix, and operator skill.

## Try it

1. Write one task brief, its acceptance command, and a fixed budget.
2. Run the single-agent condition three times and save the raw outputs and timings from your host.
3. Repeat with the bounded multi-agent prompt above, recording agents actually used and all failures.
4. Publish the raw CSV, environment details, and summary table. If you use the repo's package benchmark, label it as package handling only.

## Limits

Small samples cannot establish general superiority. Wall-clock comparisons need identical hardware and setup. Multi-agent runs inherently use more calls and may consume more tokens; equalizing budget can force a single agent into retries while multi-agent splits effort, so neither design is perfect. The skill cannot control provider latency, billing, or actual token accounting. Report what you observe and leave the rest unknown.

More: [repository README](../../README.md) · [package benchmark](../../benchmarks/README.md) · [runtime preview](../../runtime/README.md) · [field guides](README.md).
