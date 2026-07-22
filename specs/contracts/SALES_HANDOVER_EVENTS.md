# SalesHandover & SalesOutcome events v1

Outbound handover to Oversea Sales / CRM and inbound acknowledgement + outcome
feedback. This service owns neither the CRM record nor the canonical Booking.

## SalesHandoverRequested v1 (outbound)

| Dimension | Value |
|---|---|
| Semantic owner | `saleshandover` |
| Producer | `saleshandover` |
| Consumer | Sales CRM (via `integrations/salescrm`) |
| Version | v1 |
| Tenant identity | `org_id`, `workspace_id` |
| Correlation | `handover_batch_id`, `campaign_id`, `trace_id` |
| Idempotency key | `handover_batch_id` |
| Ordering | per-batch |
| Retry | idempotent; batch stays pending until acknowledged |
| Compatibility | additive |
| Rejection | empty batch / missing tenant → reject |
| PII | **high** (lead export: contacts, company) |
| Retention | batch + export snapshot retained |
| Observability | batch size, actor, ack state |

Fields: `handover_batch_id`, `qualified_lead_ids[]`, `campaign_note_snapshot`,
`export_snapshot`, `actor`, `requested_at`.

## SalesHandoverAcknowledged v1 (inbound)

Fields: `handover_batch_id`, `acknowledged_at`, `acknowledged_by`.
Idempotency key: `handover_batch_id`. Consumer: `saleshandover` → unblocks
outcome tracking.

## SalesOutcomeRecorded v1 (inbound)

| Dimension | Value |
|---|---|
| Semantic owner | Sales CRM (canonical); `salesoutcome` holds a projection |
| Producer | Sales CRM |
| Consumer | `salesoutcome` → calibrates `agentfit` + `qualification` (via policy) |
| Version | v1 |
| Tenant identity | `org_id`, `workspace_id` |
| Correlation | `qualified_lead_id`, `handover_batch_id`, `trace_id` |
| Idempotency key | `(qualified_lead_id, outcome_seq)` |
| Ordering | apply latest by `outcome_at` |
| Retry | idempotent; projection tolerates late/missing outcomes |
| Rejection | unknown lead → reject |
| PII | references + booking ref |
| Retention | projection append-only |
| Observability | outcome, booking_ref, calibration signal |

Fields: `qualified_lead_id`, `outcome`
(`accepted/rejected/lost/converted`), `lost_reason` (optional),
`booking_ref` (optional), `outcome_at`, `outcome_seq`.

Invariant: `salesoutcome` is a **projection** — never the canonical Booking/CRM
record (ADR-004).
