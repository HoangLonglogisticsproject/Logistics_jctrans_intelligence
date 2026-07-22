# CrawlRunRef v1

Inbound reference to a fenced execution of a CrawlPlan. Structural basis: the
audited `crawlrun` fence + pull/CAS/lease semantics (R2/R3), FB identity stripped.

| Dimension | Value |
|---|---|
| Semantic owner | Shared crawler runtime / Control Plane |
| Producer | Shared connector (`Automation_browser_connector`) or legacy R4 bridge |
| Consumer | `platform/jobruntime`, `sourceevidence` |
| Version | v1 |
| Tenant identity | `org_id`, `workspace_id` |
| Correlation | `crawl_run_id`, `crawl_plan_id`, `attempt`, `directive_revision`, `source_account`, `trace_id` |
| Idempotency key | `(crawl_run_id, attempt)` (the fence) |
| Ordering | attempts are append-only; a stale attempt's writes are rejected |
| Retry | new attempt = new row; monotonic run cursor |
| Compatibility | additive |
| Rejection | stale attempt or wrong tenant → stale-rejected (no mutation) |
| PII | none (references + account handle) |
| Retention | retained for evidence correlation |
| Observability | run state, heartbeat, progress, `trace_id` |

Fields: `crawl_run_id`, `crawl_plan_id`, `attempt`, `state`
(`queued/running/succeeded/stopped_safe/failed/abandoned/cancelled`),
`source_account`, `heartbeat_at`, `progress` (0–100), `cursor`.

See `RUN_FENCE.md` for the fence semantics this ref relies on.
