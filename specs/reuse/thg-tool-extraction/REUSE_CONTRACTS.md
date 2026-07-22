# Reuse Contracts (R3)

Every R3 candidate reuses a capability through a stable, versioned contract —
never a source import. This file points each R3 entry at its contract spec in
`specs/contracts/`.

| R3 capability | Contract(s) | Producer | Consumer |
|---|---|---|---|
| Campaign / directive execution | `CAMPAIGN_CONTEXT.md`, `DIRECTIVE_EXECUTION_REQUEST.md` | Control Center | `campaigncontext` |
| Crawl plan / run correlation | `CRAWL_PLAN.md`, `CRAWL_RUN_REF.md`, `RUN_FENCE.md` | Shared connector / Control Plane | `platform/jobruntime`, `sourceevidence` |
| Source evidence intake | `SOURCE_EVIDENCE.md` | Shared connector (JCtrans adapter) | `sourceevidence` |
| Transactional event delivery shape | `ENGAGEMENT_EVENTS.md`, `QUALIFIED_LEAD_EVENTS.md`, `SALES_HANDOVER_EVENTS.md` (envelope shape from audited outbox) | `platform/eventdelivery` | internal + external consumers |
| Semantic retrieval | `RETRIEVAL_CONTRACT.md` (`SemanticSearchRequest/Result`, `RetrievalDocumentUpsert`) | Retrieval service | `agentfit` via `integrations/retrieval` |
| Outreach provider | `OUTREACH_PROVIDER_CONTRACT.md` | Email provider | `outreach` via `integrations/emailprovider` |
| Sales handover / outcome | `SALES_HANDOVER_EVENTS.md` | this service / Sales CRM | `saleshandover`, `salesoutcome` |
| Tenant identity | `TENANT_CONTEXT.md` (+ ServiceEntitlement) | Platform identity | `platform/tenantcontext` |

## Contract reuse rules

- The audited **outbox Envelope/Status shape** is adopted as the *structural
  basis* for our event contracts (fields: event id / type / tenant / aggregate /
  occurred-at / trace / data; status: pending/published/failed/dead). The FB
  `EventType` list is discarded; logistics event types are defined per contract.
- The audited **retrieval `Searcher.TopK` port** is the structural basis for
  `SemanticSearchRequest/Result`. We consume the deployed retrieval service; we
  do not host the engine.
- The audited **connector pull/CAS/lease** semantics inform `CRAWL_RUN_REF` +
  the run-fence contract; FB identity fields are stripped.

Contracts are transport-neutral (no premature HTTP/NATS/Kafka binding) —
`specs/contracts/COMPATIBILITY_POLICY.md`.
