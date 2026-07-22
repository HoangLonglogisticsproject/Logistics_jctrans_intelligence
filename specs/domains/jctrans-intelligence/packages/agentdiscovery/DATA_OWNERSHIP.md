# agentdiscovery — Data Ownership

- **Canonical data (this package is the single writer):**
- cleaning/rejection records
- **Projections:**
- candidate agents (handed to agent)
- **External references (read, not owned):**
- evidence_id
- campaign scope (campaigncontext)
- **Transient state:**
- in-flight candidates
- **Writer ownership:** `agentdiscovery` is the only writer of its canonical data (ADR-004).
- **Retention:** cleaning records durable (audit)
- **PII classification:** high (contacts in candidates)

All tenant-scoped durable records carry `org_id` and `workspace_id`, enforced at
the choke point (see ../../../../architecture/SECURITY_AND_TENANCY.md).
