# campaigncontext — Test Strategy

- **Unit tests:** immutability, pinning
- **Domain invariant tests:** one revision per stored context
- **Repository integration tests:** context store round-trip (real Postgres)
- **Contract tests:** CampaignContext/DirectiveExecutionRequest acceptance
- **Tenant-isolation tests:** org+workspace scoping (org_id + workspace_id cross-tenant isolation)
- **Concurrency/idempotency tests:** idempotent re-projection of same revision
- **Failure tests:** reject unknown revision

R2-derived logic additionally requires parity tests per
../../../../reuse/thg-tool-extraction/PARITY_TEST_PLAN.md.
