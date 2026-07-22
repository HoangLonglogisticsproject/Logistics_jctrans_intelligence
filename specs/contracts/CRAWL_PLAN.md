# CrawlPlan v1

Inbound immutable collection plan derived from one DirectiveRevision. Owned by
the Control Plane; this service references it for correlation only.

| Dimension | Value |
|---|---|
| Semantic owner | Automation Control Plane |
| Producer | Control Plane |
| Consumer | `platform/jobruntime`, `sourceevidence` (correlation) |
| Version | v1 |
| Tenant identity | `org_id`, `workspace_id` |
| Correlation | `crawl_plan_id`, `directive_revision`, `campaign_id`, `trace_id` |
| Idempotency key | `crawl_plan_id` (immutable) |
| Ordering | n/a (immutable artifact) |
| Retry | safe |
| Compatibility | additive |
| Rejection | missing tenant / unknown revision → reject |
| PII | none |
| Retention | referenced; not owned |
| Observability | correlation set |

Fields: `crawl_plan_id`, `directive_revision`, `source_surfaces[]`, `scope`,
`max_items` (optional), `cursor_seed` (optional).

Invariant: a running CrawlPlan **must not mutate** when the Campaign changes
(ADR-005). This service never edits a plan; it only correlates evidence to it.
