# sourceevidence — Data Ownership

- **Canonical data (this package is the single writer):**
- immutable evidence rows
- acceptance receipts
- **Projections:**
- (none)
- **External references (read, not owned):**
- crawl_run_id, source_account (connector)
- **Transient state:**
- (none)
- **Writer ownership:** `sourceevidence` is the only writer of its canonical data (ADR-004).
- **Retention:** immutable; per evidence retention policy (replayability)
- **PII classification:** high (agent contacts/company data)

All tenant-scoped durable records carry `org_id` and `workspace_id`, enforced at
the choke point (see ../../../../architecture/SECURITY_AND_TENANCY.md).
