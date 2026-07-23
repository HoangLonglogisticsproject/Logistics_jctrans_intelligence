# ADR-0002: Service-owned data, tenancy, and event delivery

Status: accepted.

## Context

Cross-service shared tables blur ownership and create hidden coupling. The
audited platform mandates one-writer-per-table and `org_id` on every tenant
table, but enforces tenancy by hand-threaded `WHERE org_id=?` which leaked once
(`crawl_org_scope_test.go`), and has **no `workspace_id`**. "Outbox"/"inbox" as
top-level packages conflate infrastructure with the business concept of Reply.

## Decision

- **Dedicated `jctrans_intelligence` schema/database + role.** One canonical
  writer per durable entity; reads via the owner's port or an approved
  projection. No cross-service foreign keys, cross-service writes, or direct
  reads of another service's tables (incl. retrieval vectors). **No server-side
  SQLite.** Migrations owned only here; none copied from THG_tool.
- **Tenancy (resolved):** TenantContext required at every boundary (no header
  trust); repositories receive a typed `TenantScope` and the Postgres layer
  refuses to build a tenant-table query without one (primary, structural
  enforcement); every durable record carries `org_id` **and** `workspace_id`;
  RLS is defense-in-depth; no silent workspace fallback. An R4 org_id-only
  adapter bridges until platform supplies `workspace_id`, never inventing it.
- **Immutable evidence, replayable normalization:** SourceEvidence is append-only
  and idempotently accepted; normalization re-derives from it without
  re-crawling.
- **Event delivery is infrastructure**, one package `platform/eventdelivery`
  (transactional records, delivery, retry, dedup, dead-letter). Not
  `outbox`/`inbox`. The business concept of **Reply belongs to `engagement`**.

## Alternatives rejected

Shared platform database; per-method `WHERE org_id=?`; top-level `outbox`/`inbox`
packages; embedding retrieval vectors locally.

## Consequences

Strong isolation and safe extraction; cross-service data needs contracts +
events, never joins. Idempotent effects (the R1 `ApplyRunResult` replay-
classification design) keep retries safe.
