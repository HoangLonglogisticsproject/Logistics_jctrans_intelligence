# Dependency Cut

What must be severed from each reused concept so no Facebook coupling, no THG
runtime assumption, and no cross-tenant assumption crosses into this service.

## Cuts required per reused item

| Reused item | Cut |
|---|---|
| `crawlrun` fence + ApplyRunResult (R2 → `platform/jobruntime`) | rename `facebook_crawl_*` tables/columns; remove `platform='facebook'` literal (parameterize); drop the dormant campaign/source schema we don't need; Postgres-only |
| `runtime/retry.go` (R2) | drop the `CDPError` fallback branch — no CDP in this service |
| `dbutil/dialect*` (R2) | drop the SQLite dialect entirely — Postgres-only (ADR-004) |
| `dbutil.DedupHash` (R2) | none technical; re-field for evidence payloads; add a focused test (source has none) |
| `migrator` runner (R2) | drop SQLite path; author only `jctrans_intelligence` migrations (no copied content) |
| `auth/{auth,crypto}` (R2) | rename `OrgID`→tenant scope; add `workspace_id`; re-derive roles; do not import `models.go` (god file) |
| `leadDedupKey` (R2) | replace FB permalink fallback chain with JCtrans member identity + evidence URL |
| `filter.Evaluate` (R2) | rename FB-flavoured `MinReactions` to a generic engagement threshold |
| `DeriveLeadLifecycle` (R1) | replace FB comment/reply inputs with inquiry/outreach/reply events; new state set |
| `scoring/scorer` (R1) | replace reactions/comments signals with lane/volume/cargo/recency; add rubric versioning |
| ingest ordering (R1) | remove `internal/fburl` routing + `ValidateRouting`/`repairPrimaryURL` (all R0) |
| `runtime/events` taxonomy (R1) | redefine every event/field constant; rename `thg_*`→`jctrans_*`; drop FB event semantics |
| outbox Envelope/Status (R3) | discard all 7 FB-named `EventType`s; define logistics event types; build the (absent) relay + receipts |
| retrieval (R3) | do **not** import; consume via `SemanticSearchRequest/Result`; no local vector table |
| connector outbox/pair/heartbeat (R3) | strip FB identity fields (`fb_user_id`, `c_user`); consume via CrawlPlan/CrawlRun/SourceEvidence |

## Hard-cut list (never crosses the boundary)

`internal/fburl`, `internal/directpost`, `internal/services/facebook`,
`internal/ai/comment`, `internal/identity`, `internal/workspace`,
`internal/outbound/execcontext`, `internal/mailer` (for outreach), all FB
migrations, all extension selectors/stop-conditions, all `thg_*` metrics, all
FB `EventType`s, and the `models.go` god package.

## Global-assumption cuts

- **SQLite runtime** — the source's runtime store is SQLite; this service is
  Postgres-only. Every reused item is re-authored without SQLite dialect/busy
  handling.
- **org_id-only tenancy** — the source has no `workspace_id`; we add it. Until
  platform identity supplies it, the R4 tenant adapter bridges (see CSV row).
- **Hand-threaded `WHERE org_id=?`** — replaced by a choke-point (RLS or scoped
  builder), never copied per-method.
