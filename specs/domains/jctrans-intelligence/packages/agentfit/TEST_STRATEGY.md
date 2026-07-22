# agentfit — Test Strategy

- **Unit tests:** weights/thresholds (table-driven)
- **Domain invariant tests:** fit never creates lead
- **Repository integration tests:** assessment round-trip (real Postgres)
- **Contract tests:** SemanticSearchRequest/Result
- **Tenant-isolation tests:** org+workspace; tenant-first search (org_id + workspace_id cross-tenant isolation)
- **Concurrency/idempotency tests:** recompute idempotent by policy version
- **Failure tests:** retrieval down → degrade to non-semantic fit

R2-derived logic additionally requires parity tests per
../../../../reuse/thg-tool-extraction/PARITY_TEST_PLAN.md.
