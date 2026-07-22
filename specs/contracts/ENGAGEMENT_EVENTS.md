# AgentFitAssessed v1 & EngagementRecorded v1

Internal domain events. Envelope shape from the audited outbox `Envelope`/`Status`
(R3); FB `EventType`s discarded.

## AgentFitAssessed v1

| Dimension | Value |
|---|---|
| Semantic owner | `agentfit` |
| Producer | `agentfit` |
| Consumer | `outreach` (recommendation), `qualification` (evidence) |
| Version | v1 |
| Tenant identity | `org_id`, `workspace_id` |
| Correlation | `agent_id`, `campaign_id`, `rubric_version`, `fit_policy_version`, `trace_id` |
| Idempotency key | `(agent_id, campaign_id, fit_policy_version)` |
| Ordering | latest assessment by policy version wins |
| Retry | idempotent |
| Compatibility | additive |
| Rejection | unknown agent → reject |
| PII | references only |
| Retention | assessments append-only (audit of ranking) |
| Observability | score, tier, evidence keys |

Fields: `agent_id`, `score`, `tier` (`Hot/Warm/Cold`), `recommended_for_outreach`,
`evidence[]`, `fit_policy_version`, `rubric_version`.

Invariant: emitting this event **never** creates a Qualified Lead (ADR-011).

## EngagementRecorded v1

| Dimension | Value |
|---|---|
| Semantic owner | `engagement` |
| Producer | `engagement` |
| Consumer | `qualification` |
| Version | v1 |
| Tenant identity | `org_id`, `workspace_id` |
| Correlation | `agent_id`, `outreach_id`, `trace_id` |
| Idempotency key | `(outreach_id, provider_event_id)` |
| Ordering | apply latest by `occurred_at` |
| Retry | idempotent |
| Rejection | unknown outreach → reject |
| PII | recipient reference |
| Retention | append-only |
| Observability | engagement state, follow-up timers |

Fields: `agent_id`, `outreach_id`, `state`
(`delivered/opened/replied/bounced/unsubscribed/opted_out`), `occurred_at`,
`follow_up_due`, `stop_reason` (`reply`/`opt_out`/null).

Invariant: **Reply is a business signal here, not an infra inbox** (ADR-008).
