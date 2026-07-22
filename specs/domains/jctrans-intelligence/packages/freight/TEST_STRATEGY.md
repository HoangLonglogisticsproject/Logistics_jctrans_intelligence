# freight — Test Strategy

- **Unit tests:** deterministic classification/resolution (table-driven)
- **Domain invariant tests:** pure; no I/O
- **Repository integration tests:** n/a (real Postgres)
- **Contract tests:** n/a
- **Tenant-isolation tests:** n/a (reference) (org_id + workspace_id cross-tenant isolation)
- **Concurrency/idempotency tests:** n/a
- **Failure tests:** unresolvable code → explicit error, never guess

R2-derived logic additionally requires parity tests per
../../../../reuse/thg-tool-extraction/PARITY_TEST_PLAN.md.
