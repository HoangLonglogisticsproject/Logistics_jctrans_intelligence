# saleshandover — Test Strategy

- **Unit tests:** batch immutability
- **Domain invariant tests:** not CRM SoT; ack gates outcome
- **Repository integration tests:** batch round-trip (real Postgres)
- **Contract tests:** SalesHandover events
- **Tenant-isolation tests:** org+workspace (org_id + workspace_id cross-tenant isolation)
- **Concurrency/idempotency tests:** idempotent by batch id
- **Failure tests:** CRM down → batch stays pending

R2-derived logic additionally requires parity tests per
../../../../reuse/thg-tool-extraction/PARITY_TEST_PLAN.md.
