# THG_tool Current Capability Map

What exists in the audited source (commit `0595dada`), grouped by subsystem, so
reuse decisions rest on evidence rather than folder names. Paths are relative to
the THG_tool root.

## Platform / tenancy / data

- **Tenancy:** single `int64 org_id`; JWT `Claims{UserID,OrgID,Email,Role}`
  (`internal/auth/auth.go`); 4 flat roles, platform-ness = `org_id==0 &&
  IsPlatformRole` (`internal/models/models.go`). **No `workspace_id` exists.**
  Enforcement is hand-threaded `WHERE org_id=?`; a past leak is pinned by
  `internal/store/crawl/crawl_org_scope_test.go`.
- **Postgres:** staged/incomplete; runtime is SQLite. Dialect shim
  `internal/store/dbutil/dialect*.go` (tested). Migration runner
  `internal/store/migrator.go` (atomic, `-- migrate:notx`, PG advisory lock,
  tested). Naming `NNNN_desc[__sqlite|__postgres].up.sql`, forward-only.
- **Naming traps:** `internal/identity` = browser fingerprint;
  `internal/workspace` = Docker-Chrome manager. Neither is tenancy.

## Run lifecycle / events

- **`internal/store/crawlrun`** (Postgres, dormant): `Fence{OrgID,RunID,Attempt}`,
  states `queued→running→{succeeded,stopped_safe,failed,abandoned,cancelled,
  waiting_for_connector_upgrade}`, retry rows, monotonic cursor, atomic
  `ApplyRunResult` (lock→classify→apply) with replay classification. Extensively
  tested.
- **`internal/jobs`** (SQLite, live): `Task→Job` scheduler + registry;
  platform-neutral but untested.
- **No unified run model**; the two systems never meet. **No `DirectiveRevision`**
  anywhere; `internal/store/crawl` `Intent` is the recurring directive, mutated
  in place.
- **Events:** `internal/events/outbox` is **types-only, FB-named** scaffold;
  relay/consumer-receipt are prose docs, no tables. `internal/events/bus.go` is
  a live in-process SSE bus. `internal/runtime/events` is a slog taxonomy.
- **Helpers:** `runtime/retry.go` `WithRetry[T]`; `dbutil.DedupHash`;
  `coordination.DirectPostIdempotencyKey`.

## Browser connector (external to this service)

- Three runtimes: extension REST-pull connector (live), WS `outbox_ready` nudge,
  CDP/chromedp attached-session. Extension is **Facebook-only** (manifest +
  ~40 FB content scripts).
- Neutral seam exists but is bypassed: `automation/adapter_contract.js` +
  `channel_registry.js` (pure, unused on hot path); session state machine +
  allocator, `cdpclient`, `livesession`, `logstream` are neutral.
- Pull/CAS/lease outbox contract (`internal/server/agent/outbox/outbox_claim.go`)
  is the crown-jewel connector contract. Account-safety
  (`internal/session/accountsafety`) cooldown/human-required model is neutral
  logic with FB exit-reason vocabulary.

## Intelligence / lead / retrieval

- **Lead:** ingest ordering (validate→score→gate→persist→cursor,
  `internal/leadingest`); pure `DeriveLeadLifecycle` state machine
  (`internal/models/lead_lifecycle.go`, tested) — the single best lifecycle
  reuse target; pure `leadDedupKey` (`internal/store/leads/dedup_key.go`).
  **No approval / handover / qualified-lead / export layer** (deliberately "not
  a CRM").
- **Scoring:** deterministic `scoring/scorer.go` (weights + thresholds +
  org `Guidance`, vertical-neutral by design); 6-stage `filter.Evaluate`.
- **Retrieval:** `workspace_knowledge/retrieval` — Searcher port, naive/hybrid/
  pgvector/RRF impls, tenant-first pgvector CTE, fallback ladder, PII-free
  `trace.go`. Indexes **product/policy catalog assets**, not leads. In-process,
  not yet a deployed service.
- **Outreach:** no email sequence engine (mailer is invite-only SMTP);
  the real hexagonal template is `services/facebook/leadoutreach/ports.go`.

## Spec governance

- `specs/` V3 registry: per-node `SPEC_MANIFEST.json` → generated
  `SPEC_REGISTRY.json` via **stdlib-only** `scripts/build_spec_registry.py` +
  `scripts/check_spec_registry.py` + `spec-manifest.schema.json`. Generic.
- `docs/architecture/DATABASE_OWNERSHIP.md`: one-writer-per-table, reads via
  projection, `org_id` on every tenant table, append-only ledgers, three data
  planes.
