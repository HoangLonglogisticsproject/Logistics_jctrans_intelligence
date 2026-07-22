# Retrieval Contract v1

Semantic retrieval consumed as an **external service** (ADR-007). Structural
basis: audited `Searcher.TopK` port + PII-free `trace` (R3). This service never
hosts vectors or embeddings.

## RetrievalDocumentUpsert v1 (outbound)

| Dimension | Value |
|---|---|
| Semantic owner | Retrieval service |
| Producer | this service (`integrations/retrieval`) |
| Consumer | Retrieval service |
| Version | v1 |
| Tenant identity | `org_id`, `workspace_id` |
| Idempotency key | `(doc_id, content_hash)` |
| Ordering | none; last-writer by content_hash |
| Retry | idempotent |
| Compatibility | additive |
| Rejection | missing tenant → reject |
| PII | medium (agent/inquiry text) — tenant-scoped in the index |
| Retention | owned by retrieval service |
| Observability | doc_id, content_hash |

Fields: `doc_id`, `content_hash`, `type`, `tags[]`, `text`, correlation.

## SemanticSearchRequest v1 (outbound) / SemanticSearchResult v1 (inbound)

| Dimension | Value |
|---|---|
| Semantic owner | Retrieval service |
| Producer / Consumer | request: `agentfit` → retrieval; result: retrieval → `agentfit` |
| Version | v1 |
| Tenant identity | `org_id`, `workspace_id` (tenant-first filtering, non-negotiable) |
| Idempotency key | n/a (query) |
| Ordering | ranked by score |
| Retry | safe (read); degrade to non-semantic fit on failure (fallback ladder) |
| Compatibility | additive; `trace` optional |
| Rejection | missing tenant → reject (never cross-tenant search) |
| PII | query + hits may include PII text |
| Retention | not persisted here (results are transient inputs to fit) |
| Observability | `trace` (rejection reasons, PII-free) for fit auditing |

Request fields: `query`, `filter{types,states,tags}`, `k`, tenant.
Result fields: `hits[]{doc_id, score, reason}`, `trace`.

Rule: **no local vector table, no pgvector import** in this service (ADR-004,
ADR-007). The engine (R2 code) lives in `automation.retrieval`.
