# agent — Test Strategy

- **Unit tests:** identity/merge rules
- **Domain invariant tests:** one identity per member
- **Repository integration tests:** upsert/merge round-trip (real Postgres)
- **Contract tests:** n/a (internal)
- **Tenant-isolation tests:** org+workspace scoping (org_id + workspace_id cross-tenant isolation)
- **Concurrency/idempotency tests:** concurrent merge single winner
- **Failure tests:** ambiguous merge → review

R2-derived logic additionally requires parity tests per
../../../../reuse/thg-tool-extraction/PARITY_TEST_PLAN.md.
