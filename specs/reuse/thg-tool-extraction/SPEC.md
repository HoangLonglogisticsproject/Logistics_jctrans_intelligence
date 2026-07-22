# THG_tool Reuse & Extraction Specification

How this service reuses value from THG_tool **without** importing or copying its
source. Governed by ADR-009 (temporary anti-corruption layer) and ADR-001
(polyrepo boundary).

## Reuse classes

| Class | Meaning | Proof required |
|---|---|---|
| **R0** | Do not reuse. | — |
| **R1** | Reuse the architecture / behaviour / invariant concept; write a new implementation. | named source concept + why a rewrite |
| **R2** | Reuse pure code, only after dependency + test proof. | all R2 gates below |
| **R3** | Reuse the capability through a stable API / versioned event contract. | a proposed contract in `REUSE_CONTRACTS.md` |
| **R4** | Temporary anti-corruption adapter with an explicit exit condition. | owner + test + rollback + exit + removal phase |

We do **not** use vague labels (`shared`, `common`, `reusable`, "70% reused").
The claimed reuse percentage from prior JCtrans documents is **not** a target.

## R2 gates (all must hold)

Deterministic/bounded behaviour · no Facebook-specific types · no
Facebook-specific storage · no global mutable config · no hidden lifecycle · no
ownership of THG domain tables · no cross-tenant assumption · focused tests ·
small understood dependency closure · a stable owner in the target architecture.

## Hard constraints (ARCH-0)

- No source file copied from THG_tool.
- No source moved from THG_tool. THG_tool is not modified.
- No migration copied.
- No Git submodule, no cross-repository source import.
- Even R2 ("reuse pure code") is a **future BOOT-1+ activity** — ARCH-0 only
  *classifies and specifies*. When an R2 item is later realized, it is
  re-authored/adapted in this repo (rename tables, drop FB literals), not
  imported.

## Headline conclusions (from the five-agent audit)

1. **Crown-jewel R2:** `internal/store/crawlrun` — fenced run lifecycle +
   `ApplyRunResult`, transaction-proven and extensively tested. Only coupling is
   `facebook_crawl_*` table names + a `platform='facebook'` literal. Basis for
   `platform/jobruntime`.
2. **No `DirectiveRevision` exists** in the source — the Campaign / Directive /
   Plan / Run separation is **new design (R1)**, informed by the `crawlrun`
   fence and the `crawl` `Intent` concept.
3. **No approval / handover / qualified-lead / export layer exists** ("shared
   battlefield, not CRM") — `qualification`, `qualifiedlead`, `saleshandover`,
   `salesoutcome` are **greenfield (R0-build)**, not reuse.
4. **Retrieval is architecturally a clean service already** (Searcher port,
   swappable impls, tenant-first pgvector CTE, fallback ladder, PII-free trace) —
   consume it as **R3** (ADR-007); do not embed vectors here.
5. **The crawler is Facebook-and-Chrome-extension-bound end to end** — R0 for the
   selectors/dispatch; the neutral lifecycle seam (adapter registry, session
   state machine, pull/CAS/lease outbox contract) belongs to the future shared
   connector as **R3/R4**, not to this service.
6. **Spec tooling is stdlib-only and generic → R2** (registry generator, checker,
   manifest schema) — adapted here as original scripts, not copied.

See `REUSE_CATALOG.csv` for every classified candidate, `DEPENDENCY_CUT.md` for
what must be severed, `REUSE_CONTRACTS.md` for R3 contracts, and
`EXTRACTION_PLAN.md` / `ROLLOUT.md` / `PARITY_TEST_PLAN.md` for realization.
