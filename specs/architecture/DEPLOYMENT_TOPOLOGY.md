# Deployment Topology

Target implementation style: **one bounded repository, a Go modular monolith
internally, with independently deployable binaries** (ADR-002). No internal
microservices until evidence supports extraction (`EXTRACTION_CRITERIA.md`).

## Deployment units

| Binary | Role | Scales on |
|---|---|---|
| `jctrans-api` | HTTP API: campaign-context intake, reads, handover triggers, human review | request concurrency |
| `jctrans-worker` | background processing: evidence acceptance, discovery, fit, outreach sends, engagement follow-ups, qualification, event relay | evidence/outreach volume |
| `jctrans-migrate` | migration runner (run-once, advisory-locked) | n/a (job) |

All three are built from the same module and share the `internal/*` packages;
they differ only in composition root (`cmd/*`). This is a monolith with multiple
entrypoints, not microservices.

## External dependencies at runtime

- PostgreSQL (`jctrans_intelligence` schema, dedicated role).
- Retrieval service (semantic search contract).
- Email provider (outreach send contract).
- Sales CRM (handover/outcome contracts).
- Control Center (campaign-context contract).
- Shared crawler runtime / `Automation_browser_connector` (evidence + run
  events) — during transition, a temporary R4 adapter to the legacy THG runtime
  (ADR-009).

## Notes

- No browser pool, no Chrome, no CDP in this service — the crawler runtime is
  external (ADR-006). This is a pure data/intelligence service.
- The migration runner reuses the R2 migrator pattern from the audit (atomic
  apply + advisory lock + `-- migrate:notx` escape hatch), rewritten for
  Postgres-only (no SQLite dialect).
