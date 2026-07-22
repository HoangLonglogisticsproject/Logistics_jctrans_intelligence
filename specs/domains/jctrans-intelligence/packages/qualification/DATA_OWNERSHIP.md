# qualification — Data Ownership

- **Canonical data (this package is the single writer):**
- decisions (append-only) + evidence + policy version
- **Projections:**
- (none)
- **External references (read, not owned):**
- agent_id
- **Transient state:**
- (none)
- **Writer ownership:** `qualification` is the only writer of its canonical data (ADR-004).
- **Retention:** append-only (audit + calibration)
- **PII classification:** references + reviewer id

All tenant-scoped durable records carry `org_id` and `workspace_id`, enforced at
the choke point (see ../../../../architecture/SECURITY_AND_TENANCY.md).
