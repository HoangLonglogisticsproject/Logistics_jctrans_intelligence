# Contract Catalog

Transport-neutral semantic contracts crossing this service's boundary. **Specified,
not implemented** (ARCH-0). No premature binding to HTTP/NATS/Kafka
(`COMPATIBILITY_POLICY.md`). The audited outbox `Envelope`/`Status` shape and the
retrieval `Searcher` port are the structural bases where noted (R3).

## The 22 contracts → 14 files

| Contract (v1) | File | Direction |
|---|---|---|
| TenantContext | `TENANT_CONTEXT.md` | inbound (platform → service) |
| ServiceEntitlement | `TENANT_CONTEXT.md` | inbound |
| CampaignContext | `CAMPAIGN_CONTEXT.md` | inbound (Control Center) |
| DirectiveExecutionRequest | `DIRECTIVE_EXECUTION_REQUEST.md` | inbound |
| CrawlPlan | `CRAWL_PLAN.md` | inbound (Control Plane) |
| CrawlRunRef | `CRAWL_RUN_REF.md` | inbound (connector) |
| RunFence | `RUN_FENCE.md` | internal + inbound |
| SourceEvidence | `SOURCE_EVIDENCE.md` | inbound (JCtrans adapter) |
| SourceEvidenceAccepted | `SOURCE_EVIDENCE.md` | internal event |
| AgentFitAssessed | `ENGAGEMENT_EVENTS.md` | internal event |
| OutreachRequested | `OUTREACH_PROVIDER_CONTRACT.md` | outbound (email) |
| OutreachDeliveryUpdated | `OUTREACH_PROVIDER_CONTRACT.md` | inbound (provider callback) |
| EngagementRecorded | `ENGAGEMENT_EVENTS.md` | internal event |
| QualificationDecided | `QUALIFIED_LEAD_EVENTS.md` | internal event |
| QualifiedLeadCreated | `QUALIFIED_LEAD_EVENTS.md` | internal event |
| SalesHandoverRequested | `SALES_HANDOVER_EVENTS.md` | outbound (CRM) |
| SalesHandoverAcknowledged | `SALES_HANDOVER_EVENTS.md` | inbound (CRM) |
| SalesOutcomeRecorded | `SALES_HANDOVER_EVENTS.md` | inbound (CRM) |
| RetrievalDocumentUpsert | `RETRIEVAL_CONTRACT.md` | outbound (retrieval) |
| SemanticSearchRequest | `RETRIEVAL_CONTRACT.md` | outbound |
| SemanticSearchResult | `RETRIEVAL_CONTRACT.md` | inbound |
| ServiceHealthProjection | (`../architecture/OBSERVABILITY.md`) | outbound |

## Required dimensions (every contract defines all)

semantic owner · producer · consumer · version · required tenant identity ·
correlation fields · idempotency key · ordering assumptions · retry behaviour ·
compatibility policy · rejection behaviour · PII classification · retention ·
observability fields.

## Universal rules

- Every contract carries the **correlation set** (`org_id`, `workspace_id`,
  `campaign_id`, `directive_revision`, `crawl_run_id`, `rubric_version` where
  applicable) and a `trace_id`.
- Every mutating/event contract carries an **idempotency key**; consumers keep a
  receipt (`platform/idempotency`) and treat duplicates as no-ops.
- Contracts are **additive-compatible** by default (`COMPATIBILITY_POLICY.md`).
