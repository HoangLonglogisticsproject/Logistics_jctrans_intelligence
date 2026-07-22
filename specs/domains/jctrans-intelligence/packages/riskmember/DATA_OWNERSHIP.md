# riskmember — Data Ownership

- **Canonical data (this package is the single writer):**
- risk observations
- match decisions + evidence
- **Projections:**
- (none)
- **External references (read, not owned):**
- agent_id
- evidence_id
- **Transient state:**
- (none)
- **Writer ownership:** `riskmember` is the only writer of its canonical data (ADR-004).
- **Retention:** durable (compliance-relevant)
- **PII classification:** medium (risk identities)

All tenant-scoped durable records carry `org_id` and `workspace_id`, enforced at
the choke point (see ../../../../architecture/SECURITY_AND_TENANCY.md).
