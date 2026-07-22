# CampaignContext v1

Inbound projection of the exact Campaign + DirectiveRevision this service needs.
Consumed by `campaigncontext`, stored immutably.

| Dimension | Value |
|---|---|
| Semantic owner | Automation Control Center (Campaign source of truth) |
| Producer | Control Center |
| Consumer | `campaigncontext` |
| Version | v1 |
| Tenant identity | `org_id`, `workspace_id` (required) |
| Correlation | `campaign_id`, `directive_id`, `directive_revision`, `rubric_version`, `trace_id` |
| Idempotency key | `(campaign_id, directive_revision)` — a revision is immutable; re-delivery is a no-op |
| Ordering | newest `directive_revision` wins for future runs; older revisions never overwrite a stored one |
| Retry | safe (idempotent by revision) |
| Compatibility | additive; new intent fields optional |
| Rejection | missing tenant or `directive_revision` → reject; a running plan is never mutated |
| PII | low (campaign notes may reference targets) |
| Retention | immutable; retained for the life of derived leads (traceability) |
| Observability | correlation set on ingest |

Fields (normalized intent snapshot): `campaign_id`, `directive_id`,
`directive_revision`, `countries[]`, `lanes[]`, `cargo_types[]`,
`transport_modes[]`, `source_surfaces[]`, `fit_policy_ref`,
`qualification_policy_ref`, `rubric_versions{}`, `schedule_ref`,
`campaign_note_snapshot`, `crawl_run_ids[]`.

Invariant: this projection is **immutable** and must never become the mutable
Campaign source of truth (ADR-005).
