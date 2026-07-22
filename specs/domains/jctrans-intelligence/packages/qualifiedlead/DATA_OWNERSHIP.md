# qualifiedlead — Data Ownership

- **Canonical data (this package is the single writer):**
- qualified lead lifecycle records
- **Projections:**
- (none)
- **External references (read, not owned):**
- agent_id
- qualification_ref
- **Transient state:**
- (none)
- **Writer ownership:** `qualifiedlead` is the only writer of its canonical data (ADR-004).
- **Retention:** durable (lead lifecycle)
- **PII classification:** references

All tenant-scoped durable records carry `org_id` and `workspace_id`, enforced at
the choke point (see ../../../../architecture/SECURITY_AND_TENANCY.md).
