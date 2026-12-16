# Comparative orchestration protocol

The scenario catalog and result template are infrastructure, not measured results.
Do not issue provider calls without known prices and an enforceable authorized cap.
No Vanilla/AMA/Oh My OpenAgent comparison was run for V3.1.1.

1. Pin system versions, repository fixtures, acceptance tests and prompt hashes.
2. Use identical models, effort controls, permissions, token limits and dollar caps.
3. Run at least five trials per system/scenario. Randomize system order. Separate
   warm/cold cache cohorts and disclose queue, machine and provider variance.
4. Collect provider billing and host telemetry separately. Null means unavailable;
   zero requires evidence. Main/worker and reasoning/cache token accounting must
   declare whether fields overlap; never sum overlapping counters.
5. Measure monotonic start/end wall time. Define orchestration overhead using
   traced orchestration spans; do not subtract concurrent model times from wall time.
6. Use independent executable acceptance tests for task success. Report every
   failure, retry, intervention, unavailable route and missing telemetry.
7. Store one result-template-shaped JSON file per trial with sanitized evidence.
   Report medians and ranges, success counts/denominators and raw trial records.

Current blockers: no comparable installed competitor, frozen multi-file fixture,
provider billing cap or per-agent token telemetry. Tokens, model-call costs,
context utilization and efficiency improvements remain unmeasured. The local
package benchmark measures packaging operations only.
