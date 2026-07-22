# campaigncontext — Data Ownership

- **Canonical data (this package is the single writer):**
- campaign context revision (immutable)
- **Projections:**
- normalized intent snapshot
- **External references (read, not owned):**
- campaign_id, directive_id (Control Center)
- **Transient state:**
- (none)
- **Writer ownership:** `campaigncontext` is the only writer of its canonical data (ADR-004).
- **Retention:** immutable; kept for life of derived leads
- **PII classification:** low (campaign notes)

All tenant-scoped durable records carry `org_id` and `workspace_id`, enforced at
the choke point (see ../../../../architecture/SECURITY_AND_TENANCY.md).
