# Reuse Rollout

Order and safety of introducing reused concepts, and the transition strategy for
the R4 adapters. All post-ARCH-0.

## Rollout order

1. **Foundations first** — `platform/postgres` (dialect + migrator, R2),
   `platform/idempotency` (hashing, R2), `platform/jobruntime` (fence +
   ApplyRunResult + retry, R2), spec tooling (R2, already in ARCH-0). These carry
   the lowest risk and unblock everything else.
2. **Contracts next** — publish R3 contracts (`SOURCE_EVIDENCE`, `CRAWL_RUN_REF`,
   `RETRIEVAL_CONTRACT`, event envelopes) before any integration is built.
3. **Domain concepts** — R1 reimplementations land inside their owning package's
   phase (`freight`, lifecycle machine, scorer, ports).
4. **Edges last** — `integrations/*` clients (R3) and the R4 legacy bridge.

## R4 transition strategy

### Legacy crawler bridge (R4)

- **Owner:** `integrations/browserconnector` (anti-corruption layer).
- **What it does:** translates the legacy THG Facebook-style crawler's emitted
  run/evidence events into this service's `SourceEvidence` / `CrawlRun`
  contracts. **No import** of THG source; consumes its output only.
- **Compatibility test:** golden translation tests (legacy event → contract).
- **Rollback:** feature-flag the bridge; disable to stop consuming legacy events.
- **Exit condition:** `Automation_browser_connector` ships native
  `CrawlPlan`/`CrawlRun`/`SourceEvidence` contracts (phase **CONN-1**). At that
  point the bridge is deleted.

### org_id → TenantContext bridge (R4)

- **Owner:** `platform/tenantcontext`.
- **What it does:** maps org_id-only identity to `TenantContext` while
  `workspace_id` is unavailable upstream.
- **Rollback:** default `workspace_id` to a sentinel; keep records
  forward-compatible.
- **Exit condition:** platform identity supplies `TenantContext v1` with
  `workspace_id` (open question resolved) — then the bridge is removed and a
  backfill migration stamps real `workspace_id`.

## Gates

- No R2 item ships without its parity tests (`PARITY_TEST_PLAN.md`).
- No R3 integration ships before its contract is merged in `specs/contracts/`.
- No R4 adapter ships without owner + rollback + exit condition recorded in the
  CSV (both current R4 rows satisfy this).
