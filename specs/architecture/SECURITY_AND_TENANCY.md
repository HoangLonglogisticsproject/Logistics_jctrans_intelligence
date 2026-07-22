# Security and Tenancy

Tenant isolation and security posture. Improves on the audited model, which used
hand-threaded `WHERE org_id=?` with no framework guard and had a documented
cross-tenant leak (regression test `internal/store/crawl/crawl_org_scope_test.go`).

## Tenant model

- Every tenant-scoped durable record carries `org_id` **and** `workspace_id`.
- Non-platform callers with `org_id = 0` cannot access tenant data (inherited
  platform invariant).
- Tenant identity arrives as a `TenantContext` at the transport boundary
  (`specs/contracts/TENANT_CONTEXT.md`) and is threaded as an explicit scope,
  not re-derived deep in the stack.

## Enforcement at a choke point (not per-method)

The audit's key lesson: per-method `WHERE org_id=?` is one forgotten clause away
from a leak. This service enforces tenancy at a single choke point:

- **Preferred:** PostgreSQL Row-Level Security policies keyed on a
  session-scoped `app.org_id` / `app.workspace_id`, set per request/txn.
- **Or:** a scoped query builder in `platform/postgres` that refuses to build a
  tenant-table query without a `TenantContext`.

The choice is a BOOT-1 decision; both are recorded as the acceptable options.
Cross-domain projections must be explicit and annotated (the audit's
`// tenant-ok: cross-domain projection` convention is adopted).

## AuthN / AuthZ

- Service-to-service calls authenticate via the platform's mechanism; this
  service does **not** own users or global RBAC (`SERVICE_BOUNDARY.md`).
- The audited JWT + bcrypt + AES-GCM primitives (`internal/auth/{auth,crypto}.go`)
  are an **R2** basis if this service needs local operator auth — pure, stdlib +
  two libs — but role semantics are re-derived, not copied.

## Outbound safety

- Outreach is approval-gated unless an explicit campaign policy enables
  execution.
- Opt-out / unsubscribe is terminal and suppresses all future outreach
  (`engagement`).
- No CAPTCHA solving, stealth, evasion, or checkpoint bypass exists here — the
  crawler is external and governed by the shared connector's account-safety
  constitution.

## PII

- Agent contacts, outreach recipients, and engagement replies are PII. They are
  tenant-scoped, access-logged, and classified per package `DATA_OWNERSHIP.md`.
  Retention is defined per package; evidence payloads follow the retention
  policy in `sourceevidence`.
