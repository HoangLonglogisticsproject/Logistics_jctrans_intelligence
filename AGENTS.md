# Logistics JCtrans Intelligence — Cross-Agent Instructions

Bounded service of the **MultiPlatform Automation** platform. Service key:
`logistics.jctrans.intelligence`. This is a JCtrans logistics-agent sales
intelligence service, not a generic scraper and not a spam system.

This file is the top governance authority. Read it before editing anything.

## 0. Current phase

**ARCH-0 — specification only.** No runtime Go code, migrations, crawler,
browser adapter, outreach, or embeddings exist. The deliverable is the
specification system under `specs/`. Do not implement production code until an
approved package spec and its implementation phase (see
`specs/architecture/` roadmap) authorize it.

## 1. Authority order

When sources conflict, higher wins:

1. Correctness, security, tenant isolation, data integrity.
2. Explicit task scope and acceptance criteria.
3. Merged ADRs under `specs/decisions/`.
4. Merged package specs under `specs/domains/jctrans-intelligence/packages/`.
5. Architecture authorities under `specs/architecture/`.
6. Business authorities under `specs/business/`.
7. Preserve untouched behavior; simplicity; review-tool preferences.

## 2. Read-before-edit

- Editing a package → read that package's `RESPONSIBILITIES.md`,
  `DEPENDENCY_RULES.md`, `DATA_OWNERSHIP.md` first.
- Touching cross-service data → read `specs/architecture/DATA_OWNERSHIP.md` and
  the relevant `specs/contracts/` file.
- Touching reuse from THG_tool → read `specs/reuse/thg-tool-extraction/SPEC.md`.
- Ubiquitous terms are defined once in
  `specs/business/UBIQUITOUS_LANGUAGE.md`; use them, do not invent synonyms.

## 3. Hard boundaries (non-negotiable)

- **No THG_tool source import.** Reuse is by concept (R1) or by stable
  contract (R3), never by copying source or migrations. See ADR-009.
- **No shared writable database.** This service owns a dedicated
  `jctrans_intelligence` schema/database with a dedicated role. No cross-service
  foreign keys, no cross-service writes, no direct reads of another service's
  tables (including retrieval vector tables). See ADR-004.
- **No server-side SQLite** in this service.
- **One canonical writer** per durable entity. See DATA_OWNERSHIP.
- Every tenant-scoped durable record carries `org_id` and `workspace_id`.
  Non-platform callers with `org_id = 0` cannot access tenant data.
- **Campaign is not owned here.** This service owns only an immutable
  `CampaignContext` projection pinned to a `DirectiveRevision`. See ADR-005.
- **Crawler/browser runtime is not owned here.** It belongs to the shared
  Automation_browser_connector (or the legacy runtime during transition). See
  ADR-006.
- **Retrieval/embeddings are external.** Consumed via contract, never embedded,
  and vector tables are never read directly. See ADR-007.
- Outbound (outreach) is approval-gated unless an explicit campaign policy
  enables execution.
- `Agent` in business language = a JCtrans freight-forwarding company. Any AI
  runtime is `AutomationAgent`/`LLMAgent`, never `Agent`. See
  UBIQUITOUS_LANGUAGE.

## 4. Clean-code / no-noise

- One file, one cohesive reason to change. No god files. See
  `specs/architecture/PACKAGE_RULES.md`.
- No speculative abstraction, no interface with one implementation, no config
  for a value that never changes.
- No `common` / `shared` / `utils` / `helpers` / `misc` / `core` dumping
  grounds. No global `models` / `services` / `repositories` layer folders.
- No repeated placeholder files (`model.go`, `service.go`, `manager.go`).
  Name files after real concepts (`accept_evidence.go`, `assess_fit.go`).
- A package is invalid if a developer must infer its purpose from the folder
  name. Every package has a documented invariant and reason to exist.
- Prefer deletion over addition. Smallest coherent diff. Stage explicit paths.
  **Never `git add .` or `git add -A`.**

## 5. Data planes

- PostgreSQL: durable tenant-scoped source of truth for this service only.
- Cross-plane / cross-service movement uses explicit events + transactional
  outbox + idempotency (`platform/eventdelivery`). Never hidden shared tables.
- Retrieval/RAG is a separate external plane behind a contract.

## 6. Validation

ARCH-0 validation is documentation-only:

```bash
python scripts/build_spec_registry.py      # regenerate specs/SPEC_REGISTRY.json
python scripts/check_specs.py              # manifests, links, CSV, registry
```

Regenerate and commit `SPEC_REGISTRY.json` in the same change as any manifest
edit. Never hand-edit the registry.

## 7. Stop and report when

- The working tree or baseline is not clean.
- Canonical ownership of an entity is unclear.
- A task needs an unapproved migration, contract, or cross-domain redesign.
- A request conflicts with a merged ADR or package spec.
- Implementation would require a shared writable table or a THG_tool import.
