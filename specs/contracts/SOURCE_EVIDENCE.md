# SourceEvidence v1 & SourceEvidenceAccepted v1

The immutable evidence emitted by a JCtrans source adapter, and the acceptance
event. Owned by `sourceevidence`. Structural basis: audited `DedupHash`
idempotency (R2); the FB `Input` shape is **not** reused (R0).

## SourceEvidence v1 (inbound)

| Dimension | Value |
|---|---|
| Semantic owner | `sourceevidence` (this service) |
| Producer | JCtrans source adapter (shared connector) / R4 legacy bridge |
| Consumer | `sourceevidence` → `agentdiscovery` |
| Version | v1 |
| Tenant identity | `org_id`, `workspace_id` |
| Correlation | `crawl_run_id`, `attempt`, `directive_revision`, `source_account`, `campaign_id`, `trace_id` |
| Idempotency key | `payload_hash` (sha256[:16] of normalized payload) + `source_identity` |
| Ordering | none required; dedup by hash |
| Retry | idempotent (duplicate hash → AlreadyAccepted) |
| Compatibility | additive; `adapter_version` records the shape |
| Rejection | missing tenant / correlation, or unknown surface → reject |
| PII | **high** (agent contacts, company data) — retention policy applies |
| Retention | immutable; retained per evidence retention policy (replayability, ADR-012) |
| Observability | surface, adapter_version, payload_hash, correlation |

Fields: `source_surface` (`company_directory`/`inquiry_board`/`risk_member`/
`world_port`), `source_identity`, `captured_at`, `payload_hash`,
`adapter_version`, `payload` (raw or normalized per retention policy),
correlation set.

## SourceEvidenceAccepted v1 (internal event)

| Dimension | Value |
|---|---|
| Semantic owner | `sourceevidence` |
| Producer | `sourceevidence` |
| Consumer | `agentdiscovery` |
| Idempotency key | `payload_hash` |
| Rejection | n/a (post-accept) |
| PII | references only |
| Observability | acceptance receipt id, `trace_id` |

Fields: `evidence_id`, `payload_hash`, `source_surface`, correlation set,
`accepted_at`, `receipt` (`Accepted`/`AlreadyAccepted`).
