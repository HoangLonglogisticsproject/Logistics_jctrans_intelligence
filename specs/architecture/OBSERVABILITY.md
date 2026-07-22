# Observability

Owned by `platform/observability`. Merges the proposed `telemetry` + `health`
(see `PACKAGE_CATALOG.md` rejected/merged).

## Structured logging / tracing

- Structured events with a fixed field convention including the correlation set
  (`org_id`, `workspace_id`, `campaign_id`, `directive_revision`,
  `crawl_run_id`, `rubric_version`) plus `trace_id`.
- Reuse class **R1**: adopt the audited `internal/runtime/events` taxonomy
  *pattern* (name/field constants + slog + optional persistence sink), redefine
  every event constant for the logistics domain. Do **not** copy the FB-shaped
  event semantics or the `thg_*` metric names.
- Logging is single-mode (structured slog), not the audit's bimodal
  `log.Printf` + slog mix.

## Metrics

- Prometheus via promauto (R1 pattern), all metrics prefixed for this service
  (`jctrans_*`), never `thg_*`. Domain metrics: evidence accepted, agents
  discovered, fit assessments, outreach sent, replies, qualifications, handovers,
  outcomes, event-delivery lag, DLQ depth.

## Health

- `ServiceHealthProjection` (`specs/contracts/` — a projection contract, an
  **output** of observability, which is why health is not a separate package):
  reports per-dependency readiness (Postgres, retrieval, email, CRM, control
  center, connector) and pipeline liveness (run heartbeats, outbox lag).

## Traceability

- Every stage emits the correlation set so a Booking outcome is traceable to its
  campaign revision and rubric (`DATA_FLOW.md`).
- The retrieval **explainability trace** (R2 from the audit's `retrieval/trace.go`)
  is consumed via the retrieval contract for fit-decision auditing, not
  re-implemented locally.
