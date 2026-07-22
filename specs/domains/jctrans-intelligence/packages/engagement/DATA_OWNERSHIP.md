# engagement — Data Ownership

- **Canonical data (this package is the single writer):**
- engagement events (append-only)
- follow-up timers
- **Projections:**
- (none)
- **External references (read, not owned):**
- outreach_id
- agent_id
- **Transient state:**
- (none)
- **Writer ownership:** `engagement` is the only writer of its canonical data (ADR-004).
- **Retention:** append-only
- **PII classification:** recipient reference

All tenant-scoped durable records carry `org_id` and `workspace_id`, enforced at
the choke point (see ../../../../architecture/SECURITY_AND_TENANCY.md).
