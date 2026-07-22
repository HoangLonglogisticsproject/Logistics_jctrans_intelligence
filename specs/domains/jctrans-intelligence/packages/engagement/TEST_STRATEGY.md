# engagement — Test Strategy

- **Unit tests:** state transitions; follow-up timing (table-driven)
- **Domain invariant tests:** stop-on-reply/opt-out; terminal opt-out
- **Repository integration tests:** event round-trip (real Postgres)
- **Contract tests:** OutreachDeliveryUpdated/EngagementRecorded
- **Tenant-isolation tests:** org+workspace (org_id + workspace_id cross-tenant isolation)
- **Concurrency/idempotency tests:** out-of-order callbacks apply-latest
- **Failure tests:** unknown outreach → reject

R2-derived logic additionally requires parity tests per
../../../../reuse/thg-tool-extraction/PARITY_TEST_PLAN.md.
