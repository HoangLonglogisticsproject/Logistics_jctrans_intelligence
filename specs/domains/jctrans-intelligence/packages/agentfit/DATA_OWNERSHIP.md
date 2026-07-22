# agentfit — Data Ownership

- **Canonical data (this package is the single writer):**
- fit assessments (append-only)
- **Projections:**
- (none)
- **External references (read, not owned):**
- agent_id
- fit_policy_version
- rubric_version
- **Transient state:**
- semantic hits
- **Writer ownership:** `agentfit` is the only writer of its canonical data (ADR-004).
- **Retention:** assessments append-only (audit)
- **PII classification:** references only

All tenant-scoped durable records carry `org_id` and `workspace_id`, enforced at
the choke point (see ../../../../architecture/SECURITY_AND_TENANCY.md).
