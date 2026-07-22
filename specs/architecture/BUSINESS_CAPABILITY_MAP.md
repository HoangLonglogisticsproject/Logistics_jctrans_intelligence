# Business Capability Map

Every business capability in the operating model maps to exactly one owning
package. This is the traceability spine for validation gate
"every business requirement maps to an owner package".

| Business capability (from OPERATING_MODEL) | Owner package | Primary invariant |
|---|---|---|
| Project the exact campaign + directive revision to process | `campaigncontext` | context is immutable and revision-pinned |
| Capture immutable evidence from JCtrans surfaces | `sourceevidence` | evidence is immutable + idempotently accepted |
| Maintain canonical Logistics Agent identity | `agent` | one canonical identity per JCtrans member |
| Turn evidence into clean Agents | `agentdiscovery` | discovery never crawls, never scores |
| Represent freight demand signals | `inquiry` | an Inquiry is a signal, never auto-lead |
| Deterministic logistics vocabulary + rules | `freight` | pure, dependency-free, deterministic |
| Risk-member observation + exclusion decisions | `riskmember` | risk match is an input, not total qualification |
| Pre-outreach ranking | `agentfit` | high fit ≠ qualified lead |
| Send approved, versioned outreach | `outreach` | never embeds an email provider |
| Track delivery/open/reply/follow-up | `engagement` | Reply is business state, not infra inbox |
| Post-engagement qualification decision | `qualification` | qualification is post-engagement |
| Qualified Lead lifecycle | `qualifiedlead` | created only by a Qualified decision |
| Hand over leads to Oversea Sales | `saleshandover` | does not own the CRM source of truth |
| Project Sales/Booking outcomes + calibrate | `salesoutcome` | does not own canonical Booking |

## Supporting capabilities (platform + edges)

| Capability | Owner | Note |
|---|---|---|
| Tenant scoping (`org_id`,`workspace_id`) | `platform/tenantcontext` | workspace_id is a platform addition beyond THG's org_id-only model |
| Postgres connection/dialect/migrations | `platform/postgres` | R2 basis: `dbutil/dialect*`, migrator runner |
| Idempotency keys + payload hashing + receipts | `platform/idempotency` | R2 basis: `dbutil.DedupHash` |
| Transactional event delivery | `platform/eventdelivery` | not `outbox`/`inbox` (ADR-008) |
| Durable run/attempt/fence + retry | `platform/jobruntime` | R2 basis: `crawlrun` fence + `runtime/retry` |
| Structured logging/tracing + health projection | `platform/observability` | merges proposed telemetry+health |
| JCtrans surface translation | `source/*` adapters | external-platform boundary |
| External-service edges | `integrations/*` | own no business invariant |

Rejected/merged capability proposals are recorded in `PACKAGE_CATALOG.md`.
