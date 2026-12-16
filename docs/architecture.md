# Architecture and capability boundaries

```mermaid
flowchart TD
  U[User authorization and task] --> L[Host lead agent]
  S[AMA skill: 35 advisory modules] --> L
  P[Policy and selected references] --> L
  L --> Q{Small direct task?}
  Q -->|yes| D[Direct tools and verification]
  Q -->|no| W[Native host subagents with file ownership]
  W --> V[Independent evidence and acceptance checks]
  V --> M[Project checkpoint]
  D --> M
  R[Optional serial Python runtime preview] --> DB[(Local SQLite state)]
  T[Optional plugin scorer] --> E[Logical effort recommendation]
```

The Skill Edition is standalone Markdown, JSON and templates. It guides host
decisions; it does not install agents, intercept provider requests, enforce dollar
budgets, run a scheduler or restart itself. The host supplies tools, permission
enforcement and actual inference. Untrusted worker output is evidence to check,
never authority to bypass user constraints.

The optional Python runtime executes trusted local callbacks serially, with
bounded fallback, SQLite leases, checkpoints and integer credit debits. It has
no built-in provider adapters or provider billing integration. The optional V2
plugin computes effort from caller ratings. Its scorer tests do not establish
host plugin compatibility. Both existing components are preserved.

## Optional future Runtime Edition — proposal

Keep the Skill Edition independently installable. A future native plugin may
provide these interfaces, behind explicit opt-in and migration tests:

| Component | Proposed contract | Current status |
| --- | --- | --- |
| Harness adapter | discover agents, permissions, context and tool controls | planned |
| Provider adapter | authenticated invocation, usage and cancellation | planned |
| Router and effort controller | capability/price-aware decision with explicit user locks | advisory skill; scorer implemented |
| Health/fallback/circuit breaker | scoped error categories, bounded retries, cooldown | local preview only |
| Scheduler/shared state | DAG claims, leases, ownership, cancellation | serial local preview; parallel runtime planned |
| Durable engine | idempotency, verified checkpoints, uncertain-side-effect reconciliation | local preview only |
| Budget accounting | reserve before dispatch, settle actual invoice units, refuse over cap | integer local credits only |
| Observability | redacted traces, per-agent tokens/calls, provider-cost provenance | planned |
| SDK/extensions | versioned schemas, least-privilege hooks, adapter conformance | planned |

No V3.1.1 change promises this full runtime. A future implementation must separate
untrusted task data from execution authority, persist locks atomically, bind cache
entries to input/dependency fingerprints, and bound retries across child tasks.

## Efficiency without performance claims

QUICK skips delegation for small tasks. Load references progressively, reuse a
verified environment registry until configuration changes, assign exclusive file
scopes, send compact reports and retrieve only relevant memory. Stop after
acceptance checks pass. These existing policies avoid unnecessary work; token
and cost improvements have not been measured. Use the comparative benchmark
protocol before claiming savings or a speed advantage.
