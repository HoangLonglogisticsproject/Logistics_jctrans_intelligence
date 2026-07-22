# Outreach Provider Contract v1

Outbound send + inbound delivery callbacks with the email provider. `outreach`
requests; `engagement` observes. The provider is external
(`integrations/emailprovider`); no provider is embedded (the audited mailer is
invite-only SMTP — R0).

## OutreachRequested v1 (outbound)

| Dimension | Value |
|---|---|
| Semantic owner | `outreach` (this service) |
| Producer | `outreach` |
| Consumer | email provider (via `integrations/emailprovider`) |
| Version | v1 |
| Tenant identity | `org_id`, `workspace_id` |
| Correlation | `agent_id`, `outreach_id`, `sequence_step`, `campaign_id`, `template_version`, `trace_id` |
| Idempotency key | `outreach_id` (one send per sequence step) |
| Ordering | per-sequence; step N sends after step N-1's outcome |
| Retry | idempotent by `outreach_id`; bounded retries, no storms |
| Compatibility | additive |
| Rejection | approval not granted / opted-out recipient → reject (not sent) |
| PII | **high** (recipient contact, message body) |
| Retention | message snapshot retained (audit of what was sent) |
| Observability | send status, provider message ref |

Fields: `outreach_id`, `agent_id`, `recipient`, `template_ref`,
`template_version`, `message_snapshot`, `sequence_step`, correlation.

## OutreachDeliveryUpdated v1 (inbound callback)

| Dimension | Value |
|---|---|
| Semantic owner | email provider |
| Producer | provider |
| Consumer | `engagement` |
| Idempotency key | `(outreach_id, provider_event_id)` |
| Ordering | none; states may arrive out of order → apply latest by timestamp |
| Retry | idempotent |
| Rejection | unknown `outreach_id` → reject |
| PII | recipient reference |
| Retention | engagement events append-only |
| Observability | delivery state transitions |

Fields: `outreach_id`, `provider_message_ref`, `state`
(`delivered/opened/replied/bounced/unsubscribed`), `occurred_at`,
`provider_event_id`.
