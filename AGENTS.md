# Logistics JCtrans Intelligence — Cross-Agent Instructions

Bounded service of **MultiPlatform Automation**. Service key:
`logistics.jctrans.intelligence`. JCtrans logistics-agent sales intelligence —
not a generic scraper, not a spam system. Top governance authority; read before
editing.

## Phase

**ARCH-0 — specification only.** No runtime Go, migrations, crawler, browser
adapter, outreach delivery, embeddings, or UI. Do not implement production code
until an implementation phase authorizes it (IMPLEMENTATION_PLAN.md).

## Authority order

Correctness/security/tenant-isolation/data-integrity > explicit task scope >
`docs/adr/` > `specs/jctrans-intelligence/` > preserve untouched behaviour >
simplicity.

Entry point: `specs/jctrans-intelligence/SPEC.md`. Read only what the task needs.

## Hard boundaries

- **No THG_tool source import** — reuse is by concept (R1) or contract (R3),
  never copy (`specs/jctrans-intelligence/THG_TOOL_REUSE.md`). ADR-0001.
- **No shared writable database** — dedicated `jctrans_intelligence` schema, one
  canonical writer per entity, no cross-service FKs/writes, no direct vector-
  table reads, no server-side SQLite. ADR-0002.
- **No browser/crawler/vector code here** — collection is
  `Automation_browser_connector`; retrieval is `Automation_retrieval_platform`.
  ADR-0004.
- **Campaign is not owned here** — only an immutable `CampaignContext` projection
  pinned to a DirectiveRevision. ADR-0003.
- Every tenant record carries `org_id` + `workspace_id`; enforce via typed
  `TenantScope` (structural) + RLS (defense-in-depth); no header trust; no silent
  workspace fallback. `org_id = 0` (non-platform) is denied.
- Outbound (outreach) is approval-gated unless a campaign policy enables it.
- `Agent` = a JCtrans freight company; an AI runtime is `AutomationAgent`/
  `LLMAgent`, never `Agent`.

## Clean-code / no-noise

- One file, one cohesive reason to change; no god files.
- No layer folders (`models/services/repositories/handlers`); no
  `common/shared/utils/core` dumping grounds; no shared package before two
  consumers.
- Name files after concepts, not `model.go`/`service.go`/`manager.go`.
- Package responsibility lives in Go `doc.go` next to code once implemented.
- Prefer deletion over addition; smallest coherent diff; stage explicit paths.
  **Never `git add .` or `git add -A`.**

## Stop and report when

The working tree is not clean; canonical ownership is unclear; a task needs an
unapproved migration/contract/cross-domain redesign; a request conflicts with an
ADR; implementation would require a shared writable table or a THG_tool import.
