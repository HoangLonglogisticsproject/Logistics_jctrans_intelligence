# QualificationDecided v1 & QualifiedLeadCreated v1

Internal domain events for the post-engagement decision and lead creation.
Envelope shape from the audited outbox (R3).

## QualificationDecided v1

| Dimension | Value |
|---|---|
| Semantic owner | `qualification` |
| Producer | `qualification` |
| Consumer | `qualifiedlead` |
| Version | v1 |
| Tenant identity | `org_id`, `workspace_id` |
| Correlation | `agent_id`, `campaign_id`, `qualification_policy_version`, `trace_id` |
| Idempotency key | `(agent_id, campaign_id, qualification_policy_version)` |
| Ordering | latest decision by policy version |
| Retry | idempotent |
| Compatibility | additive |
| Rejection | unknown agent → reject |
| PII | references + reviewer id |
| Retention | decisions append-only (audit + calibration) |
| Observability | decision, evidence keys, reviewer |

Fields: `agent_id`, `decision`
(`Qualified/NeedsHumanReview/Nurturing/Disqualified`), `evidence[]`,
`qualification_policy_version`, `reviewer` (optional), `override_reason` (optional).

## QualifiedLeadCreated v1

| Dimension | Value |
|---|---|
| Semantic owner | `qualifiedlead` |
| Producer | `qualifiedlead` |
| Consumer | `saleshandover` |
| Version | v1 |
| Tenant identity | `org_id`, `workspace_id` |
| Correlation | `agent_id`, `qualified_lead_id`, `campaign_id`, `trace_id` |
| Idempotency key | `(agent_id, campaign_id)` — one active lead per agent per campaign |
| Ordering | n/a |
| Retry | idempotent |
| Rejection | created **only** from a `Qualified` decision — a fit score never triggers it (ADR-011) |
| PII | references |
| Retention | lead lifecycle |
| Observability | lead state |

Fields: `qualified_lead_id`, `agent_id`, `campaign_id`, `qualification_ref`,
`created_at`, `state`.
