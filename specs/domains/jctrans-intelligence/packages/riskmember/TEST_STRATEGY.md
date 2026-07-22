# riskmember — Test Strategy

- **Unit tests:** match rules
- **Domain invariant tests:** match=input not verdict
- **Repository integration tests:** observation round-trip (real Postgres)
- **Contract tests:** n/a
- **Tenant-isolation tests:** org+workspace (org_id + workspace_id cross-tenant isolation)
- **Concurrency/idempotency tests:** n/a
- **Failure tests:** ambiguous match → manual review

R2-derived logic additionally requires parity tests per
../../../../reuse/thg-tool-extraction/PARITY_TEST_PLAN.md.
