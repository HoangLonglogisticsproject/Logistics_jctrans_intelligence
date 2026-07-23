# THG_tool Reuse

How this service reuses value from THG_tool **without importing or copying its
source** (ADR-0001, ADR-0004). Baseline: [SOURCE_BASELINE.md](SOURCE_BASELINE.md).
Full table: [REUSE_CATALOG.csv](REUSE_CATALOG.csv).

## Classes

| Class | Meaning | Proof |
|---|---|---|
| R0 | Do not reuse | — |
| R1 | Reuse the design/invariant; reimplement locally | named source concept + why rewrite |
| R2 | Reuse proven **stateless** pure code, unchanged | source path+symbol, small dep closure, **focused test**, unchanged semantics |
| R3 | Consume as an external platform service / stable contract | external future owner + a semantic contract |
| R4 | Temporary compatibility adapter | owner + test + rollback + deletion condition + cutover milestone |

## Disposition vocabulary (standardized)

`KEEP_LEGACY` · `REIMPLEMENT_LOCAL` · `COPY_PURE_CODE` · `ELIGIBLE_BUT_DEFERRED`
· `CONSUME_PLATFORM_SERVICE` · `TEMPORARY_R4_ADAPTER` · `FORBIDDEN_REUSE`.

The CSV separates **`future_owner_repo`** (the final owner of the capability)
from **`local_target_package`** (the package in
`Logistics_jctrans_intelligence` that implements, consumes, or adapts it).

## The R2 correction

**`ApplyRunResult` and durable run transactions are NOT R2** — they are stateful
PostgreSQL run-lifecycle operations, not reusable pure code. Split into two
distinct items:

- **Local exact-replay / conflicting-replay classification → R1**, reimplemented
  in the **SourceEvidence acceptance workflow (EVID-1)** — the command-owning
  package, **not** `platform/idempotency`.
- **Global durable run/fence capability → R3**, `future_owner_repo` =
  **Automation_control_center** (source of truth for CrawlPlan/CrawlRun),
  consumed through **`integrations/controlcenter`** via `CrawlRunRef` / `RunFence`
  at the external **CONTROL-1** milestone. No local package owns run/fence state.

**R2 is restricted to individually proven stateless helpers whose semantics are
reusable unchanged, with a focused source test.** After re-audit, exactly one
candidate qualifies, and it is deferred:

| R2 candidate | Source path + symbol | Test | Disposition | Local target |
|---|---|---|---|---|
| SQL dialect helpers | `internal/store/dbutil/dialect{,_sqlite,_postgres}.go` · `Rebind`/`InsertReturningID`/`NowExpr` | `dialect_test.go` (focused) | **ELIGIBLE_BUT_DEFERRED** | `platform/postgres` |

`ELIGIBLE_BUT_DEFERRED`: the helpers are pure and reusable unchanged, but a
Postgres-only service may not need a dialect/multi-dialect abstraction at all —
adopt only if **BOOT-1** proves an actual need; do not preserve SQLite.

**`leadDedupKey` is downgraded R2 → R1**: its identity semantics change (URL-first
→ JCtrans member/evidence identity), so the algorithm is not reusable unchanged —
reimplement in `discovery` with a focused test.

Other former-R2 items remain **R1** (no focused test or stateful): `DedupHash`,
`WithRetry`, `migrator` runner. `filter.Evaluate` and the event envelope changed
class — see below.

## Anti-dumping-ground rule for `platform/idempotency`

`platform/idempotency` owns **only** idempotency keys, payload hashing, and
consumer receipts. It does **not** own: retry/backoff (→ `platform/eventdelivery`,
the delivery mechanism), durable run lifecycle (→ external Control Plane, R3), or
business replay classification (→ the command-owning package, e.g.
`sourceevidence` acceptance).

## Other reclassifications

- **`internal/models` role model / `IsPlatformRole` → R3** (was R1):
  `future_owner_repo` = Automation_control_center, consumed via
  `platform/tenantcontext` through `TenantContext` + `ServiceEntitlement`
  (CONTROL-1). JCtrans must not own or reimplement the platform role model.
- **`filter.Evaluate` → split into two R1 items** (no generic six-stage filter
  service): structural validity / parsing / duplicate gates → `discovery`
  (DISC-1); campaign/country/lane/cargo/business-fit policy → `agentfit` (FIT-1).
- **`internal/events/outbox` Envelope/Status → R1** (was R3): JCtrans implements
  **local** transactional event delivery in `platform/eventdelivery` (EVID-1);
  adopt only the envelope/status structure as **`DomainEventEnvelope v1`**; do
  not import Facebook `EventType`s.
- **`accountsafety` → R3** (was R1): a Browser Connector capability
  (`future_owner_repo` = Automation_browser_connector), consumed as connector
  readiness state (CONN-1); JCtrans neither owns nor implements account safety.

## Corrected totals

**R2 = 1 · R1 = 13 · R3 = 6 · R4 = 2 · R0 = 6** (28 rows).

## Reuse by mechanism (highlights)

- **R1 (reimplement local):** ApplyRunResult exact-replay design →
  `sourceevidence` (EVID-1); `DeriveLeadLifecycle` → `engagement`/`qualifiedlead`;
  `scoring/scorer` → `agentfit`; ingest ordering + filter structural gates →
  `discovery`; filter business-fit gates → `agentfit`; `leadDedupKey` →
  `discovery`; `leadoutreach/ports` → `outreach`; `runtime/events` taxonomy →
  `platform/observability`; `DedupHash` → `platform/idempotency`; `WithRetry` →
  `platform/eventdelivery`; `migrator` runner → `platform/postgres`; outbox
  envelope → `DomainEventEnvelope v1` in `platform/eventdelivery`.
- **R3 (consume external):** durable run/fence → Control Center via
  `integrations/controlcenter`; platform roles → Control Center via
  `platform/tenantcontext`; retrieval → Retrieval Platform via
  `integrations/retrieval` (FIT-1/RETR-1); connector transport + evidence
  emission + account-safety readiness → Browser Connector via
  `integrations/browserconnector` (CONN-1); adapter registry → Browser Connector.
- **R4 (transition, with deletion conditions):** legacy crawler bridge
  (`integrations/browserconnector`, delete when Browser Connector ships native
  contracts); org_id-only tenant adapter (`platform/tenantcontext`, delete when
  platform supplies `workspace_id`).
- **R0 (forbidden):** `fburl`/`directpost`/`services/facebook`/`ai/comment`;
  `identity`/`workspace`; FB migrations; invite-only `mailer`; `execcontext`; and
  the PROVISIONAL_NOT_MERGED M4A orchestrator.

## Cutover milestones

Local milestones: BOOT-1, CORE-1, EVID-1, DISC-1, FIT-1, OUTR-1, ENG-1, QUAL-1,
HAND-1 (see [IMPLEMENTATION_PLAN.md](IMPLEMENTATION_PLAN.md)). **External**
milestones live in other repositories and gate R3 consumption / R4 retirement:
**CONTROL-1** (Automation_control_center), **CONN-1**
(Automation_browser_connector), **RETR-1** (Automation_retrieval_platform).

## Dependency cut (what must be severed on reuse)

Drop the SQLite dialect (Postgres-only); drop `platform='facebook'` literals and
`facebook_crawl_*` table names; drop FB `Input`/routing; redefine all event
constants and metric names (`jctrans_*`, never `thg_*`); replace FB engagement
signals with freight signals; never carry `fb_user_id`/`c_user`. Global cuts:
SQLite runtime → Postgres-only; org_id-only tenancy → add `workspace_id`
(structural `TenantScope`, see DATA_AND_CONTRACTS.md).
