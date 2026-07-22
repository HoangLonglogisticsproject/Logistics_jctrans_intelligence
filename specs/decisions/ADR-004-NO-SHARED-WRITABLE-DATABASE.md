# ADR-004: No shared writable database

Status: **accepted** (ARCH-0). Inherits the audited
`docs/architecture/DATABASE_OWNERSHIP.md` doctrine.

## Context

Cross-service shared tables blur ownership and create hidden coupling. The
audited platform already mandates one-writer-per-table, reads via projection,
and `org_id` on every tenant table — but its tenancy is hand-threaded and leaked
once (`crawl_org_scope_test.go`).

## Decision

This service owns a **dedicated `jctrans_intelligence` schema/database** with a
dedicated role. **One canonical writer per durable entity.** No cross-service
foreign keys, no cross-service writes, no direct reads of another service's
tables (including retrieval vector tables). Every tenant-scoped record carries
`org_id` **and** `workspace_id`, enforced at a **choke point** (RLS or scoped
builder), not per-method. **No server-side SQLite.** Migrations owned only here;
no copied THG_tool migrations.

## Alternatives considered and rejected

- **Shared platform database** — rejected: violates bounded context; hidden
  coupling.
- **Per-method `WHERE org_id=?`** (the audited approach) — rejected: one
  forgotten clause is a cross-tenant leak; use a choke point.
- **Reading retrieval's vector tables directly** — rejected: consume the
  retrieval contract instead (ADR-007).

## Consequences

- Strong isolation; independent schema evolution; safe extraction later.
- Cross-service data needs contracts + events (ADR-008), never joins.

## Migration impact

Defines the DB baseline for BOOT-1. `workspace_id` availability is an open
question (RQ-1); an R4 bridge covers the gap.

## Reversal conditions

None; foundational.

## Related

`DATA_OWNERSHIP.md`, `SECURITY_AND_TENANCY.md`. Reuse: `dbutil/dialect`,
`migrator` (R2). ADR-007, ADR-008.
