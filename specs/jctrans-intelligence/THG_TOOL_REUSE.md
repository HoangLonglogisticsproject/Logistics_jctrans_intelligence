# THG_tool Reuse

How this service reuses value from THG_tool **without importing or copying its
source** (ADR-0001, ADR-0004). Baseline: [SOURCE_BASELINE.md](SOURCE_BASELINE.md).
Full table: [REUSE_CATALOG.csv](REUSE_CATALOG.csv).

## Classes

| Class | Meaning | Proof |
|---|---|---|
| R0 | Do not reuse | — |
| R1 | Reuse the design/invariant; reimplement | named source concept + why rewrite |
| R2 | Reuse proven **stateless** pure code | source path+symbol, small dep closure, **focused test**, neutral owner |
| R3 | Consume as a platform service / stable contract | a semantic contract |
| R4 | Temporary compatibility adapter | owner + test + rollback + exit condition + cutover phase |

No vague labels (`shared`, `common`, "70% reused"). No prior reuse percentage is
a target.

## The R2 correction

**`ApplyRunResult` and durable run transactions are NOT R2.** They are stateful
PostgreSQL run-lifecycle operations, not reusable pure code. Reclassified:

- **ApplyRunResult transaction + fence/run semantics → R1** (design/invariant):
  the fenced idempotent apply and replay classification
  (Applied/AlreadyApplied/StaleRejected/ConflictingReplay) inform
  `platform/idempotency` and `sourceevidence` acceptance.
- **Global durable run/fence capability → R3**: consumed as `CrawlRunRef` /
  `RunFence` from the future Automation Control Plane / Browser Connector. Not a
  local package (there is no `platform/jobruntime`).

**R2 is restricted to individually proven stateless helpers with dependency +
test evidence.** After re-audit, only two candidates qualify:

| R2 candidate | Source path + symbol | Test | Target |
|---|---|---|---|
| URL-first dedup identity | `internal/store/leads/dedup_key.go` · `leadDedupKey` | `dedup_key_test.go` (focused) | `discovery` |
| SQL dialect helpers | `internal/store/dbutil/dialect{,_sqlite,_postgres}.go` · `Rebind`/`InsertReturningID`/`NowExpr` | `dialect_test.go` (focused) | `platform/postgres` |

Everything else previously marked R2 is **downgraded to R1** for lacking a
focused source test or holding runtime/durable state: `dbutil.DedupHash` (no
test), `filter.Evaluate` (indirect test only), `runtime.WithRetry` (indirect),
`internal/auth` primitives (no test in dir), the `migrator` runner (stateful),
`logstream` (in-memory stateful). Each may become R2 later **only** by adding a
focused parity test at realization.

## Corrected totals (see CSV)

**R2 = 2 · R1 = 12 · R3 = 5 · R4 = 2 · R0 = 6** (27 rows).

## Reuse by mechanism (highlights)

- **R1 design/invariant:** ApplyRunResult/fence design → `platform/idempotency`;
  `DeriveLeadLifecycle` → `engagement`/`qualifiedlead`; `scoring/scorer`
  weights → `agentfit`; ingest ordering + `filter.Evaluate` → `discovery`;
  `leadoutreach/ports` hexagonal template → `outreach`; RBAC roles →
  `platform/tenantcontext`; `runtime/events` taxonomy → `platform/observability`;
  `migrator` runner design → `platform/postgres`.
- **R3 contracts:** retrieval engine (external platform); connector
  pull/heartbeat + adapter registry (Browser Connector); outbox envelope shape →
  `platform/eventdelivery`; global run/fence → Control Plane.
- **R4 adapters (transition, with exits):** legacy crawler bridge
  (`integrations/browserconnector`, exit when Browser Connector ships native
  contracts); org_id-only tenant adapter (`platform/tenantcontext`, exit when
  platform supplies `workspace_id`).
- **R0 (never reused):** `fburl`, `directpost`, `services/facebook`,
  `ai/comment`, `identity` (fingerprint), `workspace` (docker), `execcontext`,
  invite-only `mailer`, all FB migrations/selectors/EventTypes, and the
  PROVISIONAL_NOT_MERGED M4A orchestrator.

## Dependency cut (what must be severed on reuse)

Drop the SQLite dialect (we are Postgres-only); drop `platform='facebook'`
literals and `facebook_crawl_*` table names; drop FB `Input`/routing
(`fburl`, `ValidateRouting`); redefine all event constants and metric names
(`jctrans_*`, never `thg_*`); replace FB engagement signals with freight signals;
never carry `fb_user_id`/`c_user` fields. Global-assumption cuts: SQLite runtime
(→ Postgres-only), org_id-only tenancy (→ add `workspace_id`), hand-threaded
`WHERE org_id=?` (→ typed `TenantScope` + RLS, see DATA_AND_CONTRACTS.md).

## Parity requirement (R2 realization)

Each retained R2 item ships with a re-authored focused parity test proving the
behaviour it reuses (dedup fallback ordering; dialect `?`→`$N` rewrite +
`RETURNING`). R2 without a passing parity test is downgraded to R1. No source is
copied — items are re-authored in this repo.
