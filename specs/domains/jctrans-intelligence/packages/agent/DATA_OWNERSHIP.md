# agent — Data Ownership

- **Canonical data (this package is the single writer):**
- agent identity + profile + lanes + contacts
- **Projections:**
- (none)
- **External references (read, not owned):**
- evidence_id (sourceevidence)
- **Transient state:**
- (none)
- **Writer ownership:** `agent` is the only writer of its canonical data (ADR-004).
- **Retention:** durable; updated as new evidence arrives
- **PII classification:** high (contacts)

All tenant-scoped durable records carry `org_id` and `workspace_id`, enforced at
the choke point (see ../../../../architecture/SECURITY_AND_TENANCY.md).
