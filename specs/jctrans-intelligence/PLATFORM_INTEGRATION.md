# Platform Integration

How `logistics.jctrans.intelligence` fits the MultiPlatform Automation SaaS —
transitional and target topology. All repos form one product and communicate
through **versioned APIs/events only**.

## Non-negotiable communication rules

Repositories must **not** communicate through:

- cross-repository source imports;
- shared writable database tables;
- cross-service foreign keys;
- direct writes into another service's schema.

Only versioned APIs and events cross a service boundary.

## Target topology

```text
Automation_control_center
  → owns Tenant, Workspace, RBAC, Campaign, DirectiveRevision, CrawlPlan, CrawlRun (source of truth)
  → provides CrawlRunRef + RunFence

Automation_browser_connector
  → shared browser runtime + platform adapters:
    browser sessions, readiness, DOM/network understanding, navigation,
    pagination, virtual scrolling, throttling, heartbeat, progress,
    cancellation, JCtrans collection adapters
  → consumes CrawlRunRef + RunFence
  → emits SourceEvidence

Logistics_jctrans_intelligence  (THIS repo)
  → JCtrans domain intelligence + outreach lifecycle:
    CampaignContext projection, evidence normalization, agent/inquiry/freight,
    discovery, risk, fit, outreach, engagement, qualification, lead, handover
  → owns NO browser code, NO vectors, NO Campaign source of truth

Automation_retrieval_platform
  → embeddings, vector indexing, semantic retrieval (SemanticSearch contract)
```

Data flow: Control Center compiles intent → DirectiveRevision → CrawlPlan and
provides CrawlRunRef + RunFence; Browser Connector consumes CrawlRunRef + RunFence
and emits SourceEvidence; **this service** consumes SourceEvidence and runs the
intelligence pipeline; it calls
Retrieval for semantic similarity, the email provider for sends, and Sales CRM
for handover; outcomes flow back to calibrate fit/qualification.

## Transitional topology

`Automation_control_center` and `Automation_browser_connector` do not exist yet
as separate services. During transition, this repo bridges to THG_tool
capabilities through **explicit R4 anti-corruption adapters** — never source
imports:

```text
THG_tool (legacy Facebook Sales Intelligence runtime)
  → temporary campaign/run + connector capabilities
  → R4 adapters (integrations/browserconnector, platform/tenantcontext)
      · legacy crawler bridge: translates legacy run/evidence output into
        SourceEvidence / CrawlRunRef contracts (no FB model leaks inward)
      · org_id-only tenant adapter: maps legacy identity to TenantContext
        without inventing workspace_id
  → Logistics_jctrans_intelligence
```

Each R4 adapter has an owner, a compatibility test, a rollback flag, and an
explicit exit condition (see THG_TOOL_REUSE.md + REUSE_CATALOG.csv):

- **Legacy crawler bridge** — exits when `Automation_browser_connector` ships
  native CrawlPlan/CrawlRun/SourceEvidence contracts; then deleted.
- **org_id-only tenant adapter** — exits when platform identity supplies
  `TenantContext v1` with `workspace_id` (RQ-1); then deleted + backfill.

## External capabilities consumed (not owned)

| Capability | Owner | Contract | Class |
|---|---|---|---|
| Tenant/Workspace/RBAC/Campaign/Directive/Plan/Run | Control Center | TenantContext, CampaignContext, DirectiveExecutionRequest, CrawlPlan, CrawlRunRef, RunFence | R3 |
| Browser collection + connector | Browser Connector | CrawlRunRef, SourceEvidence, connector pull/heartbeat | R3 (target) / R4 (transition) |
| Semantic retrieval + embeddings | Retrieval Platform | SemanticSearchRequest/Result, RetrievalDocumentUpsert | R3 |
| Email send + callbacks | Email provider | OutreachRequested, OutreachDeliveryUpdated | R3 |
| Sales CRM / Booking | Sales CRM | SalesHandover*, SalesOutcomeRecorded | R3 |

## Deliberately excluded infrastructure

No Kafka, service mesh, Kubernetes-specific coupling, or distributed workflow
engine is introduced without current operational evidence. Cross-service
delivery uses the transactional outbox + versioned events
(`platform/eventdelivery`); intra-service calls are in-process (modular
monolith).
