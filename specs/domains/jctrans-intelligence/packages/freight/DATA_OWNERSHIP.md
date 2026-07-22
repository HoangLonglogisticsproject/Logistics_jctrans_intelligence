# freight — Data Ownership

- **Canonical data (this package is the single writer):**
- reference data (ports, unlocode) — optional local cache
- **Projections:**
- (none)
- **External references (read, not owned):**
- (none)
- **Transient state:**
- (none)
- **Writer ownership:** `freight` is the only writer of its canonical data (ADR-004).
- **Retention:** static reference data
- **PII classification:** none

All tenant-scoped durable records carry `org_id` and `workspace_id`, enforced at
the choke point (see ../../../../architecture/SECURITY_AND_TENANCY.md).
