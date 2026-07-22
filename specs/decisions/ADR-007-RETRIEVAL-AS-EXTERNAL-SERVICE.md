# ADR-007: Retrieval and embeddings as an external platform service

Status: **accepted** (ARCH-0).

## Context

The audit found retrieval is already architecturally a clean service (Searcher
port, swappable naive/hybrid/pgvector/RRF impls, tenant-first pgvector CTE,
fallback ladder, PII-free trace) — it simply isn't deployed as one. It carries
zero Facebook coupling and indexes catalog assets, not leads.

## Decision

Retrieval and embeddings are an **external platform service** (`automation.retrieval`).
This service **consumes** it via `RETRIEVAL_CONTRACT` (SemanticSearchRequest/Result,
RetrievalDocumentUpsert). This service has **no local vector table, no pgvector
import, no embedding models.** The retrieval *engine code* is R2 — but it lives
in the retrieval service, not here.

## Alternatives considered and rejected

- **Embed pgvector in this service** — rejected: violates ADR-004 (no direct
  vector-table access), couples embedding infra into a data service, duplicates
  a shareable engine.
- **Reimplement retrieval from scratch here** — rejected: the tenant-first CTE +
  fallback ladder are non-trivial and correct; reuse them (R2) in the retrieval
  service.

## Consequences

- `agentfit` gets semantic similarity via contract; on retrieval failure it
  degrades to non-semantic fit (fallback pattern).
- The retrieval corpus is re-modelled for logistics (agents/inquiries), reusing
  the engine.

## Migration impact

FIT-1 depends on the retrieval service being deployed (RQ-3).

## Reversal conditions

Only if a dedicated retrieval service proves unavailable and an embedded
read-only replica is justified — would require a new ADR.

## Related

`agentfit`, `integrations/retrieval`. Contract: RETRIEVAL_CONTRACT. Reuse:
retrieval engine (R3 here / R2 there).
