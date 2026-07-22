# sourceevidence — Test Strategy

- **Unit tests:** hash stability, immutability
- **Domain invariant tests:** append-only; duplicate=AlreadyAccepted
- **Repository integration tests:** accept round-trip (real Postgres)
- **Contract tests:** SourceEvidence acceptance
- **Tenant-isolation tests:** org+workspace scoping (org_id + workspace_id cross-tenant isolation)
- **Concurrency/idempotency tests:** concurrent accept of same hash → single stored row
- **Failure tests:** reject missing correlation

R2-derived logic additionally requires parity tests per
../../../../reuse/thg-tool-extraction/PARITY_TEST_PLAN.md.
