# agentdiscovery — Test Strategy

- **Unit tests:** normalization/dedup
- **Domain invariant tests:** never scores; records reasons
- **Repository integration tests:** candidate write (real Postgres)
- **Contract tests:** n/a
- **Tenant-isolation tests:** org+workspace (org_id + workspace_id cross-tenant isolation)
- **Concurrency/idempotency tests:** concurrent dedup
- **Failure tests:** ambiguous → cleaning record + review

R2-derived logic additionally requires parity tests per
../../../../reuse/thg-tool-extraction/PARITY_TEST_PLAN.md.
