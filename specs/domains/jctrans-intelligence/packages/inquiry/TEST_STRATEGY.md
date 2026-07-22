# inquiry — Test Strategy

- **Unit tests:** direction classification
- **Domain invariant tests:** signal never auto-lead
- **Repository integration tests:** record round-trip (real Postgres)
- **Contract tests:** n/a
- **Tenant-isolation tests:** org+workspace (org_id + workspace_id cross-tenant isolation)
- **Concurrency/idempotency tests:** n/a
- **Failure tests:** reject malformed routing

R2-derived logic additionally requires parity tests per
../../../../reuse/thg-tool-extraction/PARITY_TEST_PLAN.md.
