# Data and Contracts

Data ownership, tenancy, and the cross-service contract catalog. Contracts are
**transport-neutral** semantic shapes (no HTTP/NATS/Kafka binding yet) and are
specified here as a table, not one file per contract.

## Data ownership (ADR-0002)

- **One canonical writer per durable entity.** Another package writing it is a
  violation. Reads go through the owner's read port or an approved projection,
  never into another package's rows.
- **Dedicated `jctrans_intelligence` schema/database + dedicated role.**
  Migrations owned only here; no copied THG_tool migrations. **No** cross-service
  foreign keys, cross-service writes, or direct reads of another service's tables
  (including retrieval vector tables). **No server-side SQLite.**
- **Append-only** for SourceEvidence, engagement events, decisions, and
  event-delivery/audit tables — corrections are new rows.
- **Immutable evidence, replayable normalization:** a normalization rule change
  re-derives canonical records from stored evidence without re-crawling.

### Canonical writers

| Entity | Writer | Append-only |
|---|---|---|
| campaign context revision | campaigncontext | yes |
| source evidence + receipt | sourceevidence | yes |
| canonical agent | agent | no |
| inquiry | inquiry | no |
| freight reference value | freight | no (reference) |
| risk observation + match | risk | evidence append-only |
| fit assessment | agentfit | yes |
| outreach sequence + snapshot | outreach | snapshot append-only |
| engagement event | engagement | yes |
| qualification decision | qualification | yes |
| qualified lead | qualifiedlead | no |
| handover batch + outcome projection | handover | append-only |
| event-delivery record | platform/eventdelivery | yes |

## Tenancy (resolved — ADR-0002)

One consistent model, decided (was RQ-5, now closed):

- **TenantContext is required at every application boundary.** No trust in
  user-supplied tenant headers; the boundary derives tenant identity from the
  authenticated platform token.
- **Repositories receive a typed `TenantScope`**, never loose tenant strings.
  The Postgres layer **refuses to build a tenant-table query without a
  `TenantScope`** — this is the primary, structural enforcement.
- **Every tenant-scoped durable record carries `org_id` and `workspace_id`.**
- **PostgreSQL RLS is defense-in-depth**, keyed on session-scoped
  `app.org_id`/`app.workspace_id` — not the sole enforcement.
- **No silent workspace fallback.** A missing `workspace_id` is an error, not a
  default.

The audited THG source is `org_id`-only (no `workspace_id`) and enforced tenancy
by hand-threaded `WHERE org_id=?`, which leaked once
(`crawl_org_scope_test.go`). We do not repeat that. Until platform identity
supplies `workspace_id`, an **R4 legacy adapter** in `platform/tenantcontext`
represents org-only legacy context explicitly, **never invents `workspace_id`**,
and is unusable once the platform workspace contract is available (exit: BOOT-1
→ removed when RQ-1 resolves; a backfill migration then stamps real
`workspace_id`).

## Failure & idempotency posture

Idempotent **effects**, not idempotent calls: evidence acceptance, event
delivery, and outcome application are keyed so a retry re-produces the same
committed state (the audited `ApplyRunResult` replay classification —
Applied/AlreadyApplied/StaleRejected/ConflictingReplay — is the R1 design
lesson). Durable-first then notify (transactional outbox relays after commit).
Exponential backoff with cancellation; bounded retries; dead-letter inspected,
not auto-replayed. `NeedsHumanReview`/checkpoints are terminal, not retried.

## Contract catalog (transport-neutral, v1)

Every cross-service contract carries `trace_id` and the correlation/tenant
fields applicable to that contract (from `org_id`, `workspace_id`, `campaign_id`,
`directive_revision`, `crawl_run_id`, `rubric_version`) — not every correlation
field is required on every contract. Retryable commands and events carry an
idempotency key **where their operation requires deduplication** (see the
Idempotency-key column below); context/value contracts such as `TenantContext`
and `ServiceEntitlement` do not automatically require one, and
`SemanticSearchRequest/Result` require one only if a specific operation contract
defines that need. Contracts follow additive-compatible versioning (breaking
change → new major + migration window). Wrong-tenant or required-field-missing
payloads are rejected, not partially processed.

| Contract | Dir | Producer → Consumer | Idempotency key | PII |
|---|---|---|---|---|
| TenantContext / ServiceEntitlement | in | platform identity → tenantcontext | — (identity) | none |
| CampaignContext | in | Control Center → campaigncontext | (campaign_id, directive_revision) | low |
| DirectiveExecutionRequest | in | Control Plane → campaigncontext + run correlation | crawl_plan_id | none |
| CrawlPlan | in | Control Plane → run correlation | crawl_plan_id | none |
| CrawlRunRef | in | connector/Control Plane → run correlation | (crawl_run_id, attempt) [the fence] | none |
| RunFence | in | connector/Control Plane → all run-correlated writes | (org_id, crawl_run_id, attempt) | none |
| SourceEvidence | in | JCtrans adapter (connector) → sourceevidence | payload_hash + source_identity | high |
| SourceEvidenceAccepted | evt | sourceevidence → discovery | payload_hash | refs |
| AgentFitAssessed | evt | agentfit → outreach, qualification | (agent_id, campaign_id, fit_policy_version) | refs |
| OutreachRequested | out | outreach → emailprovider | outreach_id | high |
| OutreachDeliveryUpdated | in | provider → engagement | (outreach_id, provider_event_id) | recipient |
| EngagementRecorded | evt | engagement → qualification | (outreach_id, provider_event_id) | recipient |
| QualificationDecided | evt | qualification → qualifiedlead | (agent_id, campaign_id, qualification_policy_version) | refs |
| QualifiedLeadCreated | evt | qualifiedlead → handover | (agent_id, campaign_id) | refs |
| SalesHandoverRequested | out | handover → salescrm | handover_batch_id | high |
| SalesHandoverAcknowledged | in | salescrm → handover | handover_batch_id | refs |
| SalesOutcomeRecorded | in | salescrm → handover | (qualified_lead_id, outcome_seq) | refs |
| RetrievalDocumentUpsert | out | integrations/retrieval → retrieval platform | (doc_id, content_hash) | medium |
| SemanticSearchRequest / Result | out/in | agentfit ↔ retrieval platform | — (query) / ranked | query text |
| ServiceHealthProjection | out | observability → platform | — | none |

Notes: the event-envelope shape (event id / type / tenant / aggregate /
occurred-at / trace / data; status pending/published/failed/dead) is adopted
from the audited outbox scaffold (R3 shape); its FB event-type list is discarded.
The `Searcher.TopK` port shape (tenant-first filtering) is the basis for
SemanticSearchRequest/Result — the engine stays external (retrieval platform).
No contract contains a Facebook model. Contract implementation lives in
`contracts/` as versioned schemas when built — see [../../contracts/README.md](../../contracts/README.md).
