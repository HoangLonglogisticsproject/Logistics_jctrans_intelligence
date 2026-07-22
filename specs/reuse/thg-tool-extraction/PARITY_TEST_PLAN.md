# Parity Test Plan

For every R2 realization, prove the re-authored code preserves the audited
behaviour it claims to reuse. R2 without parity proof is downgraded to R1.

## R2 parity requirements

| R2 item | Parity assertion | Source tests to mirror |
|---|---|---|
| Fence + ApplyRunResult | stale attempt rejected; wrong-org rejected; deterministic replay = AlreadyApplied; conflicting replay mutates nothing; concurrent applies → single winner | `apply_test.go`, `apply_fence_test.go`, `apply_concurrency_test.go` |
| ClaimNextRun / Enqueue | `SKIP LOCKED` single-claim; idempotent enqueue per source | `claim_test.go`, `enqueue_test.go` |
| Heartbeat / recover | fenced heartbeat no-ops on stale; one retry row per parent | `heartbeat_test.go`, `recover_test.go` |
| retry/backoff | exponential doubling; honors context cancellation | `cdp_runtime_test.go` (indirect) → write direct |
| dialect shim | Rebind `?`→`$N`; `InsertReturningID` via RETURNING | `dialect_test.go` |
| migrator runner | atomic apply+version; run-once; `-- migrate:notx`; advisory lock serializes | `migrator_hardening_test.go`, `migrator_topology_test.go` |
| DedupHash | identical input → identical 16-hex; field-order stable | (none in source — write new) |
| leadDedupKey | URL-first fallback ordering; stable identity | `dedup_key_test.go` |
| filter.Evaluate | each stage short-circuits in order | (via crawl tests → write direct) |
| spec tooling | deterministic registry (sorted by id, LF, no wall-clock); drift `--check` fails on mismatch | `test_build_spec_registry.py`, `test_check_spec_registry.py` |

## Rules

- Parity tests are **re-authored** against the target implementation, not copied
  from THG_tool.
- Where the source lacks a test (DedupHash, filter direct), a new test is
  **required** before the item may keep R2.
- Tenant-isolation parity: every fenced/tenant-scoped item gets a cross-tenant
  isolation test (mirroring the source's `crawl_org_scope_test.go` lesson),
  extended to `org_id` **and** `workspace_id`.
- Integration parity for Postgres items runs against a real Postgres
  (`pgvector`-free) in CI — the source gates real-PG tests on a DSN env var;
  this service makes real-PG the default for `platform/*` integration tests.
