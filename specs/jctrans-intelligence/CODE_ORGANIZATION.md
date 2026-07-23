# Code Organization

How source will be organized (ADR-0001). **Documented, not created** — ARCH-0
builds no packages. When implementation starts, package responsibility lives in
Go `doc.go` next to the code; this file is the standing rulebook.

## Shape

A **Go modular monolith**: one module, business-domain packages under
`internal/`, three deployable binaries from one module:

- `cmd/jctrans-api` — HTTP API (request-bound).
- `cmd/jctrans-worker` — background processing (volume-bound).
- `cmd/jctrans-migrate` — migration runner (run-once, advisory-locked).

No internal microservices until ≥2 evidence-backed triggers hold (independent
scale + cadence + DB ownership + failure boundary + stable contract + team +
compliance). A large folder is never a reason to extract. Retrieval and the
crawler are already external — not extractions.

## Proposed tree (illustrative — do not create in ARCH-0)

```text
internal/
  campaigncontext/  sourceevidence/  agent/  inquiry/  freight/
  discovery/        risk/            agentfit/
  outreach/         engagement/      qualification/  qualifiedlead/  handover/
  normalization/    companydirectory/ inquiryboard/ riskmemberlist/
  integrations/     controlcenter/ browserconnector/ retrieval/ emailprovider/ salescrm/
  platform/         tenantcontext/ postgres/ idempotency/ eventdelivery/ observability/
cmd/{jctrans-api,jctrans-worker,jctrans-migrate}/
db/migrations/      # jctrans_intelligence schema, owned only here
```

## Rules

1. **Business-first packages.** Each owns its model, policy, and PostgreSQL
   adapter. **No** global `models/`, `services/`, `repositories/`, `handlers/`,
   `managers/` layer folders.
2. **No dumping grounds** — no `common`, `shared`, `utils`, `helpers`, `misc`,
   `core`. A helper is allowed only with a named, domain-neutral owner package
   and a proof it is neutral. No shared package before two real consumers exist.
3. **One file, one cohesive reason to change.** No god files, no catch-all
   `Service` type, no repo-wide DTO/errors/constants file. Split by
   responsibility, not by line count.
4. **Name files after concepts/behaviour** — `accept_evidence.go`,
   `merge_agent.go`, `classify_direction.go`, `assess_fit.go`, `record_reply.go`,
   `schedule_followup.go`, `qualify_agent.go`, `handover_batch.go`. Never
   `model.go` / `service.go` / `manager.go`.
5. **A package is invalid if its purpose must be inferred from the folder name.**
6. **Composition roots** (`cmd/*`) wire dependencies and own no policy.
7. **No browser/crawler/vector code here** (ADR-0004): no browser selectors, no
   session logic, no crawler orchestration, no pgvector. This is a pure
   data/intelligence service.
8. **No THG_tool source import** — reuse is by concept (R1) or contract (R3),
   never by copy (see THG_TOOL_REUSE.md).

## Package approval gate

A planned package may be marked **APPROVED** (ready for its implementation phase)
only when it has all of:

- one primary capability and one explicit unique invariant;
- one canonical writer boundary where it owns durable data;
- concrete commands/queries and input/output contracts (not placeholders);
- traceability to a business requirement in SPEC.md;
- a non-generic test intent (invariant + idempotency + tenant-isolation +
  failure) and a named implementation phase.

Packages failing the gate are rejected or merged (see PACKAGE_CATALOG.md
rejected list). Until implementation, every package here is **proposed**, not
approved.

## Scale note

Write-heaviest packages (`sourceevidence`, `engagement`, `platform/eventdelivery`)
are append-only and shardable by tenant. `agentfit` is compute-heavy but
recomputable (no durable coupling). Detailed per-package profiles are omitted
deliberately — they belong in `doc.go` when built, not in speculative docs.
