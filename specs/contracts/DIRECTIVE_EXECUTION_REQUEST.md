# DirectiveExecutionRequest v1

Inbound request that a specific DirectiveRevision be executed (a run scheduled).
Establishes the link CampaignContext → CrawlPlan → CrawlRun.

| Dimension | Value |
|---|---|
| Semantic owner | Automation Control Plane |
| Producer | Control Plane |
| Consumer | `campaigncontext` (correlation) + `platform/jobruntime` |
| Version | v1 |
| Tenant identity | `org_id`, `workspace_id` |
| Correlation | `campaign_id`, `directive_id`, `directive_revision`, `crawl_plan_id`, `trace_id` |
| Idempotency key | `crawl_plan_id` (a plan is immutable per revision) |
| Ordering | per-plan; a newer revision produces a new plan, never mutates a running one |
| Retry | idempotent by `crawl_plan_id` |
| Compatibility | additive |
| Rejection | unknown `directive_revision` or missing tenant → reject |
| PII | none |
| Retention | retained for run correlation |
| Observability | correlation set |

Fields: `crawl_plan_id`, `campaign_id`, `directive_id`, `directive_revision`,
`source_surfaces[]`, `scope` (countries/lanes/cargo), `schedule_ref`.

Note: this service **consumes** execution requests for correlation; it does not
own the scheduler or dispatch (ADR-006). The immutable plan derives from exactly
one revision (ADR-005).
