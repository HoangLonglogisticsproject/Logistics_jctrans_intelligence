# inquiry — Data Ownership

- **Canonical data (this package is the single writer):**
- inquiry records
- **Projections:**
- (none)
- **External references (read, not owned):**
- agent_id
- evidence_id
- **Transient state:**
- (none)
- **Writer ownership:** `inquiry` is the only writer of its canonical data (ADR-004).
- **Retention:** durable; status transitions
- **PII classification:** medium (routing details)

All tenant-scoped durable records carry `org_id` and `workspace_id`, enforced at
the choke point (see ../../../../architecture/SECURITY_AND_TENANCY.md).
