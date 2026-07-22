# salesoutcome — Data Ownership

- **Canonical data (this package is the single writer):**
- outcome projection (append-only)
- **Projections:**
- calibration signals
- **External references (read, not owned):**
- qualified_lead_id
- booking_ref
- **Transient state:**
- (none)
- **Writer ownership:** `salesoutcome` is the only writer of its canonical data (ADR-004).
- **Retention:** append-only projection
- **PII classification:** references + booking ref

All tenant-scoped durable records carry `org_id` and `workspace_id`, enforced at
the choke point (see ../../../../architecture/SECURITY_AND_TENANCY.md).
