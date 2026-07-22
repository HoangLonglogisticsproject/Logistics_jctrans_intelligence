# ADR-009: Temporary anti-corruption layer for THG_tool

Status: **accepted** (ARCH-0).

## Context

Until `Automation_browser_connector` exists, the only source of JCtrans-style
crawl evidence may be the legacy THG runtime, which is Facebook/Chrome-bound. We
must consume value without letting the Facebook model leak inward or importing
THG source.

## Decision

Bridge to the legacy THG runtime through a **temporary anti-corruption layer**
(R4) in `integrations/browserconnector`, which translates the legacy runtime's
emitted run/evidence output into this service's `SourceEvidence`/`CrawlRun`
contracts. **No THG_tool source is imported or copied** (ADR-001). The ACL is
feature-flagged with a rollback and an explicit exit condition. A second R4 ACL
maps org_id-only identity to `TenantContext` until `workspace_id` exists.

## Alternatives considered and rejected

- **Import THG_tool packages** — rejected: forbidden; drags FB coupling and
  couples releases.
- **Wait for the shared connector before any evidence** — rejected: blocks all
  downstream phases indefinitely.
- **Let FB DTOs flow inward** — rejected: corrupts the domain model.

## Consequences

- Downstream phases can proceed on translated evidence now.
- Two R4 adapters must be tracked and removed on their exit conditions.

## Migration impact

Crawler ACL exit: **CONN-1** (shared connector ships native contracts). Tenant
ACL exit: platform supplies `TenantContext v1` with `workspace_id` (RQ-1). Both
have compatibility tests, rollback, and removal phases recorded in the CSV.

## Reversal conditions

The ACLs are *designed* to be reversed (deleted) at their exit conditions.

## Related

`integrations/browserconnector`, `platform/tenantcontext`. Reuse: legacy bridge
(R4), org_id→TenantContext (R4). `ROLLOUT.md`. ADR-001, ADR-006.
