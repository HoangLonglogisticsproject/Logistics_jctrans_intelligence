# outreach — Test Strategy

- **Unit tests:** sequence state machine
- **Domain invariant tests:** approval-gated; snapshot immutable
- **Repository integration tests:** sequence round-trip (real Postgres)
- **Contract tests:** OutreachRequested
- **Tenant-isolation tests:** org+workspace (org_id + workspace_id cross-tenant isolation)
- **Concurrency/idempotency tests:** idempotent by outreach_id
- **Failure tests:** opted-out recipient → not sent

R2-derived logic additionally requires parity tests per
../../../../reuse/thg-tool-extraction/PARITY_TEST_PLAN.md.
