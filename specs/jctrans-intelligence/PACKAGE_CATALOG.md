# Package Catalog

Every planned package. **Proposed, not created.** Fields per package: meaning ·
owns · does not own · unique invariant · inputs→outputs · commands/queries ·
allowed deps · forbidden deps · txn/idempotency boundary · phase · reuse class.
Reuse classes are grounded in [THG_TOOL_REUSE.md](THG_TOOL_REUSE.md).

Reuse legend: R0 don't reuse · R1 reuse design, reimplement · R2 reuse proven
pure code · R3 consume as platform service · R4 temporary adapter.

---

## Business packages (13)

### campaigncontext
- **Meaning:** local immutable projection of the exact Campaign + DirectiveRevision needed to process JCtrans intelligence.
- **Owns:** context revision, normalized intent snapshot, fit/qualification policy refs, rubric versions, correlation to crawl runs.
- **Does not own:** mutable Campaign, prompt compiler, scheduler, RBAC.
- **Invariant:** immutable and pinned to exactly one DirectiveRevision; never the mutable Campaign source of truth.
- **In→Out:** CampaignContext/DirectiveExecutionRequest → stored revision.
- **Commands/Queries:** ProjectCampaignContext / GetContextForRun, GetActiveContext.
- **Allowed:** platform/tenantcontext, platform/postgres, integrations/controlcenter. **Forbidden:** any business package, vendor SDKs, HTTP handlers.
- **Boundary:** single revision insert; idempotent by (campaign_id, directive_revision).
- **Phase:** CORE-1. **Reuse:** R1 (new; no DirectiveRevision in source).

### sourceevidence
- **Meaning:** immutable evidence emitted by a JCtrans surface adapter, idempotently accepted.
- **Owns:** evidence rows (surface, identity, captured time, payload hash, adapter version, correlation, payload), acceptance receipt, exact-replay/conflicting-replay acceptance classification.
- **Does not own:** canonical Agent/Inquiry, fit, qualification, run/fence lifecycle.
- **Invariant:** append-only + idempotent acceptance by payload_hash + source_identity; corrections are new rows; replay is classified (exact-replay vs conflicting-replay), the command-owning package's job — not `platform/idempotency`.
- **In→Out:** SourceEvidence → SourceEvidenceAccepted + receipt.
- **Commands/Queries:** AcceptEvidence / GetEvidence, ListEvidenceForRun.
- **Allowed:** platform/idempotency, platform/postgres, platform/tenantcontext, campaigncontext(read). **Forbidden:** agent, inquiry, agentfit, browser/DOM types.
- **Boundary:** per-evidence accept; duplicate hash → AlreadyAccepted.
- **Phase:** EVID-1. **Reuse:** R1 exact-replay/conflicting-replay acceptance-classification design (from `ApplyRunResult`); payload hashing lives in `platform/idempotency`.

### agent
- **Meaning:** canonical JCtrans freight-forwarding company/member.
- **Owns:** member identity, normalized profile, membership, verification, contacts, known capabilities/lanes, first/last-seen.
- **Does not own:** source payload, fit score, qualification, vectors, email state.
- **Invariant:** one canonical identity per member; identity stable across campaigns.
- **In→Out:** candidates (from discovery) → canonical Agent + AgentCanonicalized.
- **Commands/Queries:** UpsertAgent, MergeAgent / GetAgent, FindByMemberIdentity.
- **Allowed:** freight, platform/*. **Forbidden:** agentfit, outreach, qualification, integrations/emailprovider.
- **Boundary:** per-agent merge txn; concurrent merge → single winner.
- **Phase:** CORE-1. **Reuse:** R1 (lifecycle-derive design).

### inquiry
- **Meaning:** freight demand/opportunity observed on JCtrans — a signal, not a lead.
- **Owns:** origin/destination, POL/POD, cargo, volume/weight, mode, incoterm, posting time, agent ref, evidence ref, status.
- **Does not own:** Agent identity, fit, qualification.
- **Invariant:** a signal; never auto-becomes a Qualified Lead.
- **In→Out:** evidence (via discovery) → Inquiry + InquiryObserved.
- **Commands/Queries:** RecordInquiry / ListInquiriesForAgent, ListRecentInquiries.
- **Allowed:** freight, agent(read), platform/*. **Forbidden:** agentfit, qualification, outreach.
- **Boundary:** per-inquiry insert.
- **Phase:** CORE-1. **Reuse:** R1.

### freight
- **Meaning:** pure logistics vocabulary and deterministic rules.
- **Owns:** country, port, UN/LOCODE, lane, cargo type, transport mode, incoterm, trade direction, weight, volume; World Port resolution (reference data).
- **Does not own:** crawler, outreach, persistence orchestration, vectors.
- **Invariant:** pure and deterministic; no I/O; no business policy.
- **In→Out:** raw port/lane/cargo strings → normalized freight values.
- **Commands/Queries:** — / ResolvePort, BuildLane, ClassifyDirection.
- **Allowed:** stdlib only. **Forbidden:** every other package (leaf).
- **Boundary:** none (pure); unresolvable code → explicit error, never guess.
- **Phase:** CORE-1. **Reuse:** R1 (new deterministic domain).

### discovery
- **Meaning:** workflow turning accepted SourceEvidence into clean, canonical Agent + Inquiry candidates.
- **Owns:** evidence→candidate conversion, validation, normalization orchestration, deduplication, canonical merge decision, campaign-scope filtering, cleaning/rejection records.
- **Does not own:** crawling, scheduling, fit scoring, qualification.
- **Invariant:** never crawls, never scores; every rejection/merge records evidence + typed reason; replayable from evidence.
- **In→Out:** SourceEvidenceAccepted → candidates to agent/inquiry + cleaning records.
- **Commands/Queries:** DiscoverFromEvidence / GetCleaningRecord.
- **Allowed:** sourceevidence(read), agent, inquiry, freight, normalization/*, campaigncontext(read), platform/*. **Forbidden:** agentfit, outreach, browser/DOM types.
- **Boundary:** per-batch; dedup idempotent.
- **Phase:** DISC-1. **Reuse:** R1 ingest ordering; R1 leadDedupKey (re-keyed to JCtrans member/evidence identity — not reusable unchanged, downgraded from R2); R1 filter **structural/parse/duplicate gates only** (business-fit gates belong to `agentfit`).

### risk
- **Meaning:** Risk Member observations and Agent-to-risk match decisions.
- **Owns:** risk observations, normalized risk identity, agent↔risk match, evidence, exclusion/manual-review decision.
- **Does not own:** total qualification, Agent identity, fit.
- **Invariant:** risk match is an input (exclusion/review), never total qualification; a matched agent is never silently dropped.
- **In→Out:** risk evidence (normalization/riskmemberlist) → match decision + evidence.
- **Commands/Queries:** RecordRiskObservation, MatchAgent / GetRiskDecision.
- **Allowed:** agent(read), platform/*. **Forbidden:** agentfit(import), qualification(import).
- **Boundary:** per-match; evidence append-only.
- **Phase:** FIT-1. **Reuse:** R1.

### agentfit
- **Meaning:** pre-outreach ranking decision (who to contact, in what priority).
- **Owns:** fit score, tier (Hot/Warm/Cold), recommended-for-outreach, evidence, policy/rubric version.
- **Does not own:** qualification, qualified lead, outreach send, vector store.
- **Invariant:** a high fit score never creates a Qualified Lead; fit uses only pre-contact signals; semantic similarity comes from the external retrieval contract, never a local vector table.
- **In→Out:** agent + inquiry + risk + SemanticSearchResult → AgentFitAssessed.
- **Commands/Queries:** AssessFit / GetFit.
- **Allowed:** agent(read), inquiry(read), risk(read), freight, integrations/retrieval, platform/*. **Forbidden:** qualification, outreach, pgvector.
- **Boundary:** per-assessment; idempotent by policy version; recomputable.
- **Phase:** FIT-1. **Reuse:** R1 scorer weights/threshold model; R1 filter **business-fit gates** (country/lane/cargo/campaign) — the fit half of the split `filter.Evaluate`.

### outreach
- **Meaning:** approved, versioned message sends to selected Agents.
- **Owns:** template ref + version, message snapshot, recipient selection, send request, sequence state, provider message ref, send status.
- **Does not own:** an email provider (internal), delivery/open/reply state.
- **Invariant:** never embeds a provider; uses approved versioned templates; sent message is snapshotted; approval-gated unless campaign policy enables execution.
- **In→Out:** AgentFitAssessed (recommendation) → OutreachRequested.
- **Commands/Queries:** RequestOutreach / GetSequenceState.
- **Allowed:** agent(read), agentfit(read/events), integrations/emailprovider, platform/*. **Forbidden:** engagement(writes), a concrete email provider.
- **Boundary:** per-send; idempotent by outreach_id; bounded retries, no storms.
- **Phase:** OUTR-1. **Reuse:** R1 (hexagonal ports template); sequence engine greenfield.

### engagement
- **Meaning:** communication state after outreach — delivery/open/reply/follow-up. Not an inbox.
- **Owns:** delivered/opened/replied/bounced/unsubscribed/opted-out, last contact, follow-up due/attempt, stop-on-reply, stop-on-opt-out.
- **Does not own:** sending, event-delivery infra, any email/FB inbox.
- **Invariant:** Reply is a business signal (not infra inbox); opt-out/unsubscribe is terminal; follow-ups stop on reply/opt-out.
- **In→Out:** OutreachDeliveryUpdated (provider callback) → EngagementRecorded.
- **Commands/Queries:** RecordDelivery, RecordReply, ScheduleFollowup / GetEngagement, ListFollowupsDue.
- **Allowed:** outreach(read), platform/*. **Forbidden:** outreach(writes), platform/eventdelivery-as-inbox.
- **Boundary:** per-event append-only; out-of-order callbacks apply-latest; idempotent by (outreach_id, provider_event_id).
- **Phase:** ENG-1. **Reuse:** R1 (delivery→verify→reply ledger + lifecycle-derive design).

### qualification
- **Meaning:** post-engagement business decision.
- **Owns:** decision (Qualified/NeedsHumanReview/Nurturing/Disqualified), evidence, policy version, human review/override.
- **Does not own:** Qualified Lead lifecycle, Sales CRM tables, fit scoring.
- **Invariant:** post-engagement; only a Qualified decision creates a Qualified Lead; must not write Sales CRM tables.
- **In→Out:** agent + fit evidence + inquiry + engagement + risk + policy → QualificationDecided.
- **Commands/Queries:** QualifyAgent, RecordReview / GetQualification.
- **Allowed:** agent/agentfit/inquiry/engagement/risk (read/events), platform/*. **Forbidden:** integrations/salescrm(writes), qualifiedlead(import).
- **Boundary:** per-decision append-only; idempotent by policy version; conflict → NeedsHumanReview.
- **Phase:** QUAL-1. **Reuse:** greenfield (absent in source) + R1 human-override idiom.

### qualifiedlead
- **Meaning:** lifecycle of an Agent that passed qualification.
- **Owns:** qualified-lead lifecycle + state transitions.
- **Does not own:** the qualification decision, the handover batch, CRM record.
- **Invariant:** created only by a Qualified decision (never a fit score); one active lead per agent per campaign.
- **In→Out:** QualificationDecided(Qualified) → QualifiedLeadCreated.
- **Commands/Queries:** CreateQualifiedLead, AdvanceLead / GetLead, ListLeadsForHandover.
- **Allowed:** qualification(events), platform/*. **Forbidden:** agentfit, handover(import).
- **Boundary:** per-lead; idempotent creation by (agent, campaign).
- **Phase:** QUAL-1. **Reuse:** greenfield + R1 lifecycle machine.

### handover
- **Meaning:** batch handover of Qualified Leads to Oversea Sales, plus the local projection of the Sales/Booking outcome that returns.
- **Owns:** handover batch, selected leads, campaign-note + export snapshot, actor/time, acknowledgement state, handover events; **local Sales/Booking outcome projection** + calibration feedback (merged from the former `salesoutcome`).
- **Does not own:** the Sales CRM source of truth or canonical Booking record.
- **Invariant:** not the CRM source of truth; batch immutable once requested; outcome projection tolerates late/missing outcomes; calibration feeds fit/qualification via policy versions, never imports.
- **In→Out:** QualifiedLead selection → SalesHandoverRequested; ← SalesHandoverAcknowledged, SalesOutcomeRecorded.
- **Commands/Queries:** CreateHandoverBatch, AcknowledgeBatch, RecordOutcome / GetBatch, GetOutcome, GetCalibrationSignal.
- **Allowed:** qualifiedlead(read), integrations/salescrm, platform/eventdelivery, platform/*. **Forbidden:** CRM table ownership; direct fit/qualification import.
- **Boundary:** per-batch + per-outcome; idempotent by batch id / (lead, seq).
- **Phase:** HAND-1. **Reuse:** greenfield + R3 event contract.

---

## Evidence-normalization boundaries (3)

Interpret JCtrans source schemas and normalize evidence into domain candidates.
**They never touch a browser** (ADR-0004). Owned by this repo; consumed by
`discovery` and `risk`.

- **normalization/companydirectory** — interpret JCtrans Company Directory evidence → Agent candidates. Reuse: R0/R1 (JCtrans schema is greenfield).
- **normalization/inquiryboard** — interpret JCtrans Inquiry Board evidence → Inquiry candidates. Reuse: R0/R1.
- **normalization/riskmemberlist** — interpret JCtrans Risk Member evidence → risk observations. Reuse: R0/R1.

World-Port resolution is **not** a normalization package — it is reference data
owned by `freight`.

## Integration boundaries (5)

Own **no** business invariant; implement ports owned by business/platform
packages; talk to external services via versioned contracts.

- **integrations/controlcenter** — CampaignContext, DirectiveExecutionRequest, CrawlPlan, **CrawlRunRef, RunFence**, TenantContext, ServiceEntitlement inbound (Control Center is the source of truth for tenant/roles and run/fence). R3.
- **integrations/browserconnector** — consume emitted **SourceEvidence** + connector pull/heartbeat + account-safety readiness from the Browser Connector; hosts the temporary R4 legacy-crawler bridge. Run/fence comes from Control Center via `integrations/controlcenter`, not here. R3 (target) / R4 (transition).
- **integrations/retrieval** — SemanticSearchRequest/Result, DocumentUpsert to the external retrieval platform. R3.
- **integrations/emailprovider** — outreach send + delivery callbacks. R3 (provider); sequence engine is greenfield in `outreach`.
- **integrations/salescrm** — handover export + outcome/ack. R3.

## Minimal infrastructure boundaries (5)

Domain-neutral; each with a proven neutral owner (no helper soup).

- **platform/tenantcontext** — TenantContext + typed TenantScope (`org_id` + `workspace_id`); entitlement check. Hosts the R4 org_id-only legacy adapter. Reuse: **R3** roles/entitlement consumed from Automation_control_center via TenantContext + ServiceEntitlement (JCtrans does not reimplement roles) + R4 org_id-only adapter.
- **platform/postgres** — pool, dialect helpers (adopt only if needed), migration runner. Reuse: **R2** dialect helpers (tested, **ELIGIBLE_BUT_DEFERRED** — Postgres-only may not need them); R1 migrator-runner design.
- **platform/idempotency** — idempotency keys, payload hashing, consumer receipts **only**. Does **not** own retry/backoff (→ `platform/eventdelivery`), run lifecycle (→ external Control Plane), or business replay classification (→ the command-owning package, e.g. `sourceevidence`). Reuse: R1 `DedupHash` payload hashing (with a focused test).
- **platform/eventdelivery** — transactional event records, delivery, **retry/backoff**, dedup, dead-letter. **Not** `outbox`/`inbox`; business Reply belongs to `engagement`. Reuse: **R1** — local transactional delivery; adopt the envelope/status structure as `DomainEventEnvelope v1` (no FB EventTypes) + retry + relay.
- **platform/observability** — structured logging/tracing fields, metrics (`jctrans_*`, never `thg_*`), health projection. Reuse: R1 (taxonomy pattern).

> There is deliberately **no** `platform/jobruntime` package. Durable run/fence
> is an external Control-Plane capability **owned by Automation_control_center**,
> consumed as `CrawlRunRef`/`RunFence` via `integrations/controlcenter` (R3). Its
> local exact-replay/conflicting-replay design informs the `sourceevidence`
> acceptance workflow (R1) — **not** `platform/idempotency`, which owns only
> keys/hashing/receipts. See THG_TOOL_REUSE.md.

## Rejected / merged proposals

| Proposal | Decision | Reason |
|---|---|---|
| `salesoutcome` | **Merged** → `handover` | The outcome projection has the same writer boundary and lifecycle as handover; a separate package added a folder, not an invariant. |
| `platform/jobruntime` | **Rejected** | Durable run/fence is not owned here (external Control Plane, R3). Its design informs `platform/idempotency`. |
| `platform/telemetry` + `platform/health` | **Merged** → `platform/observability` | Neither owns durable data or an independent invariant; health is an output of observability. |
| `source/*` collection adapters | **Moved out** → `Automation_browser_connector` | Browser collection (DOM/session/nav/scroll/throttle) is not owned here (ADR-0004). This repo keeps only `normalization/*`. |
| `source/worldport` | **Folded** → `freight` | Port resolution is deterministic reference data, not a source adapter. |
| `matching` | **Rejected** | Not a capability; agent↔campaign is `agentfit`, agent↔risk is `risk`. |
| `leadgeneration` / `inquiryintelligence` / `forwarderdiscovery` | **Rejected** | Umbrella/synonym names owning no invariant; use the ubiquitous terms. |
| `notifications` | **Rejected** | Delivery is `platform/eventdelivery`; channel is an integration. |
| `outbox` / `inbox` | **Rejected** | Patterns, not top-level capabilities; `inbox` collides with business Reply (→ `engagement`). |
| `common` / `shared` / `utils` / `core` | **Rejected** | Dumping grounds (CODE_ORGANIZATION rule 2). |
| global `models` / `services` / `repositories` / `handlers` | **Rejected** | Layer folders (ADR-0001). |
