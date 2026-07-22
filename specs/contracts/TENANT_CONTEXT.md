# TenantContext v1 & ServiceEntitlement v1

Inbound identity contracts from platform identity. Establish who the tenant is
and whether they may use this service.

## TenantContext v1

| Dimension | Value |
|---|---|
| Semantic owner | Platform identity |
| Producer | Platform identity / API gateway |
| Consumer | `platform/tenantcontext` (all packages via scope) |
| Version | v1 |
| Tenant identity | `org_id` (int64, required); `workspace_id` (required — **see open question**) |
| Correlation | `trace_id` |
| Idempotency key | n/a (identity, not an event) |
| Ordering | n/a |
| Retry | n/a |
| Compatibility | additive; `workspace_id` may arrive as a later-added required field |
| Rejection | `org_id = 0` for a non-platform caller → 403; missing tenant → reject |
| PII | none (identifiers only) |
| Retention | request-scoped; not persisted as a record |
| Observability | `org_id`, `workspace_id`, `trace_id` on every log line |

Fields: `org_id`, `workspace_id`, `subject` (user/service id), `roles[]`,
`trace_id`.

> **Open question (RQ-1):** the audited source has **no `workspace_id`** — only
> `org_id`. Whether platform identity supplies `workspace_id` today is
> unresolved; until it does, the R4 tenant bridge maps org_id-only identity to
> this contract (`reuse/.../ROLLOUT.md`).

## ServiceEntitlement v1

| Dimension | Value |
|---|---|
| Semantic owner | Platform entitlement |
| Producer | Platform entitlement |
| Consumer | `platform/tenantcontext` |
| Version | v1 |
| Tenant identity | `org_id`, `workspace_id` |
| Idempotency key | n/a |
| Compatibility | additive |
| Rejection | not entitled to `logistics.jctrans.intelligence` → 403 |
| PII | none |
| Retention | cache with TTL; not source of truth |
| Observability | entitlement decision logged with `trace_id` |

Fields: `org_id`, `workspace_id`, `service_key` (`logistics.jctrans.intelligence`),
`entitled` (bool), `limits` (optional).
