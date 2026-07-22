# outreach — Data Ownership

- **Canonical data (this package is the single writer):**
- sequence state
- message snapshots (append-only)
- **Projections:**
- (none)
- **External references (read, not owned):**
- agent_id
- provider_message_ref
- **Transient state:**
- (none)
- **Writer ownership:** `outreach` is the only writer of its canonical data (ADR-004).
- **Retention:** message snapshot retained (audit)
- **PII classification:** high (recipient + body)

All tenant-scoped durable records carry `org_id` and `workspace_id`, enforced at
the choke point (see ../../../../architecture/SECURITY_AND_TENANCY.md).
