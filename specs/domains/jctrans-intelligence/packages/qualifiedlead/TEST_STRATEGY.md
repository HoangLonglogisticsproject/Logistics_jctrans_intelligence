# qualifiedlead — Test Strategy

- **Unit tests:** lifecycle transitions
- **Domain invariant tests:** Qualified-only creation; one active per agent/campaign
- **Repository integration tests:** lead round-trip (real Postgres)
- **Contract tests:** QualifiedLeadCreated
- **Tenant-isolation tests:** org+workspace (org_id + workspace_id cross-tenant isolation)
- **Concurrency/idempotency tests:** idempotent creation by (agent,campaign)
- **Failure tests:** duplicate create → no-op

R2-derived logic additionally requires parity tests per
../../../../reuse/thg-tool-extraction/PARITY_TEST_PLAN.md.
