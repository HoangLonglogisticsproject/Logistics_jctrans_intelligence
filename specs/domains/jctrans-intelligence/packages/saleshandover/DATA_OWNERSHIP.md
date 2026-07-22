# saleshandover — Data Ownership

- **Canonical data (this package is the single writer):**
- handover batches + snapshots + ack state
- **Projections:**
- (none)
- **External references (read, not owned):**
- qualified_lead_ids
- campaign_id
- **Transient state:**
- (none)
- **Writer ownership:** `saleshandover` is the only writer of its canonical data (ADR-004).
- **Retention:** batch + export snapshot retained
- **PII classification:** high (lead export)

All tenant-scoped durable records carry `org_id` and `workspace_id`, enforced at
the choke point (see ../../../../architecture/SECURITY_AND_TENANCY.md).
