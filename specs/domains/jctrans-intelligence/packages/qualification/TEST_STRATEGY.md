# qualification — Test Strategy

- **Unit tests:** decision rules
- **Domain invariant tests:** post-engagement; Qualified→lead only
- **Repository integration tests:** decision round-trip (real Postgres)
- **Contract tests:** QualificationDecided
- **Tenant-isolation tests:** org+workspace (org_id + workspace_id cross-tenant isolation)
- **Concurrency/idempotency tests:** idempotent by policy version
- **Failure tests:** conflict → NeedsHumanReview

R2-derived logic additionally requires parity tests per
../../../../reuse/thg-tool-extraction/PARITY_TEST_PLAN.md.
