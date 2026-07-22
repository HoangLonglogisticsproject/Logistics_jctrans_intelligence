# salesoutcome — Test Strategy

- **Unit tests:** projection apply-latest
- **Domain invariant tests:** projection only; tolerates absence
- **Repository integration tests:** outcome round-trip (real Postgres)
- **Contract tests:** SalesOutcomeRecorded
- **Tenant-isolation tests:** org+workspace (org_id + workspace_id cross-tenant isolation)
- **Concurrency/idempotency tests:** idempotent by (lead,seq)
- **Failure tests:** unknown lead → reject; missing outcome tolerated

R2-derived logic additionally requires parity tests per
../../../../reuse/thg-tool-extraction/PARITY_TEST_PLAN.md.
