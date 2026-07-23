# Implementation Plan

Nine delivery phases. **Not executed** in ARCH-0. Each phase: scope · packages ·
prerequisite contracts · reuse entries · acceptance tests · forbidden scope ·
completion evidence. Reuse entries reference [REUSE_CATALOG.csv](REUSE_CATALOG.csv).

Every phase's acceptance tests include, per touched package: invariant tests,
idempotency/concurrency tests, `org_id`+`workspace_id` tenant-isolation tests,
and failure tests (real Postgres for repository tests). Migrations are
forward-only, owned only here, never copied from THG_tool.

**External milestones** gate R3 consumption and R4 retirement but are delivered
in other repositories, not here: **CONTROL-1** (Automation_control_center —
tenant/roles, campaign/directive, run/fence), **CONN-1**
(Automation_browser_connector — collection + evidence emission), **RETR-1**
(Automation_retrieval_platform — semantic retrieval). Until each lands, an R4
adapter or a degraded path bridges the gap (see REUSE_CATALOG.csv).

### BOOT-1 — Foundation
- **Scope:** api/worker/migrate binaries, config, health, observability, Postgres pool + migration runner, TenantContext/TenantScope, CI.
- **Packages:** platform/{tenantcontext, postgres, observability}.
- **Prereq contracts:** TenantContext, ServiceHealthProjection.
- **Reuse:** R2 dialect helpers (ELIGIBLE_BUT_DEFERRED — adopt only if a real need appears; Postgres-only); R1 migrator-runner design + events taxonomy; **R3 platform roles/entitlement consumed from Automation_control_center** via TenantContext + ServiceEntitlement (external CONTROL-1 — do not reimplement roles); R4 org_id-only tenant adapter.
- **Acceptance:** migrate runs once under advisory lock; TenantScope refuses unscoped tenant queries; health reports dependency readiness; CI green.
- **Forbidden:** any business logic, browser code, vectors.
- **Done when:** a request flows api→worker→Postgres with tenant scope enforced structurally; RLS policy present as defense-in-depth.

### CORE-1 — Domain primitives
- **Scope:** CampaignContext projection, Freight, Agent, Inquiry.
- **Packages:** campaigncontext, freight, agent, inquiry.
- **Prereq contracts:** CampaignContext, DirectiveExecutionRequest.
- **Reuse:** R1 (new DirectiveRevision design; lifecycle-derive concept).
- **Acceptance:** context immutable + revision-pinned; freight resolution deterministic (table tests); agent identity/merge invariants; inquiry never auto-leads.
- **Forbidden:** evidence intake, scoring, outreach.
- **Done when:** a CampaignContext revision persists immutably with the correlation set; freight/agent/inquiry primitives pass invariant tests.

### EVID-1 — Source evidence + local event delivery
- **Scope:** SourceEvidence contract, idempotent acceptance, immutable persistence, and local transactional event delivery.
- **Packages:** sourceevidence, platform/idempotency, platform/eventdelivery.
- **Prereq contracts:** SourceEvidence, SourceEvidenceAccepted, DomainEventEnvelope v1.
- **Reuse:** R1 ApplyRunResult exact-replay/conflicting-replay classification → the `sourceevidence` acceptance workflow (not `platform/idempotency`); R1 DedupHash → `platform/idempotency` (payload hashing, with a new focused test); R1 `DomainEventEnvelope v1` + retry/backoff → `platform/eventdelivery` (envelope structure only, no FB EventTypes).
- **Acceptance:** duplicate evidence → AlreadyAccepted; append-only; exact-replay vs conflicting-replay classified correctly; outbox relays after commit; cross-tenant isolation.
- **Forbidden:** discovery, scoring; retry/backoff or run lifecycle inside `platform/idempotency`.
- **Done when:** evidence is accepted idempotently and stored immutably with correlation, and domain events deliver transactionally.

### DISC-1 — Discovery
- **Scope:** evidence normalization, Agent cleaning, deduplication, Agent/Inquiry persistence.
- **Packages:** discovery, normalization/{companydirectory, inquiryboard}.
- **Prereq contracts:** SourceEvidenceAccepted.
- **Reuse:** R1 leadDedupKey (re-keyed to member/evidence identity, focused test); R1 ingest ordering; R1 filter **structural/parse/duplicate gates only** (business-fit gates belong to `agentfit` in FIT-1; no generic filter service).
- **Acceptance:** dedup identity + fallback ordering (focused test); rejections/merges record typed reasons; replayable from evidence; never crawls.
- **Forbidden:** fit, outreach, any browser selector.
- **Done when:** accepted evidence yields clean canonical Agents + Inquiries with cleaning records.

### FIT-1 — Risk + Fit
- **Scope:** Risk Member interpretation, retrieval integration, Agent Fit.
- **Packages:** risk, normalization/riskmemberlist, agentfit, integrations/retrieval.
- **Prereq contracts:** SemanticSearchRequest/Result, AgentFitAssessed.
- **Reuse:** R1 scorer weights; R1 filter **business-fit gates** (country/lane/cargo/campaign) → `agentfit`; R3 retrieval consumed from Automation_retrieval_platform (external RETR-1; degrade to non-semantic fit until available).
- **Acceptance:** fit never creates a lead; risk match is an input not a verdict; retrieval-down → degrade to non-semantic fit; tenant-first search.
- **Forbidden:** qualification verdict, outreach send, local vector table.
- **Done when:** agents are ranked with evidence + policy version, using external retrieval.

### OUTR-1 — Outreach
- **Scope:** Outreach policy + sequence, email-provider integration.
- **Packages:** outreach, integrations/emailprovider.
- **Prereq contracts:** OutreachRequested.
- **Reuse:** R1 hexagonal ports template (sequence engine greenfield); R0 mailer (not reused).
- **Acceptance:** approval-gated; message snapshot immutable; idempotent by outreach_id; opted-out recipient never sent; no retry storms.
- **Forbidden:** engagement tracking, embedding a provider.
- **Done when:** an approved sequenced send is requested via the provider port.

### ENG-1 — Engagement
- **Scope:** delivery/open/reply/bounce/opt-out/follow-up.
- **Packages:** engagement.
- **Prereq contracts:** OutreachDeliveryUpdated, EngagementRecorded.
- **Reuse:** R1 delivery→verify→reply ledger + lifecycle-derive design.
- **Acceptance:** out-of-order callbacks apply-latest; stop-on-reply/opt-out; opt-out terminal; idempotent by (outreach_id, provider_event_id).
- **Forbidden:** the qualification decision; naming this `inbox`.
- **Done when:** engagement state + follow-up timers are driven by provider callbacks.

### QUAL-1 — Qualification + Lead
- **Scope:** Qualification, Qualified Lead, human review.
- **Packages:** qualification, qualifiedlead.
- **Prereq contracts:** QualificationDecided, QualifiedLeadCreated.
- **Reuse:** greenfield (absent in source) + R1 human-override idiom + R1 lifecycle machine.
- **Acceptance:** post-engagement only; only Qualified creates a lead; conflict → NeedsHumanReview; one active lead per agent/campaign.
- **Forbidden:** CRM writes.
- **Done when:** engaged agents receive a versioned decision and Qualified ones become leads.

### HAND-1 — Handover + outcome
- **Scope:** the Sales Handover capability only — batch export, Control Center projection, Sales acknowledgement + outcome projection.
- **Packages:** handover, integrations/salescrm (uses `platform/eventdelivery` delivered in EVID-1).
- **Prereq contracts:** SalesHandoverRequested/Acknowledged, SalesOutcomeRecorded.
- **Reuse:** greenfield (no THG source owns handover). Retirement of the R4 legacy crawler bridge is gated by the external CONN-1 milestone, not by HAND-1.
- **Acceptance:** batch immutable; ack gates outcome; outcome projection tolerates late/missing; calibration via policy version, not import; CRM down → batch pending.
- **Forbidden:** owning the CRM/Booking source of truth.
- **Done when:** Qualified Leads are handed over with campaign notes, acknowledged, and outcomes projected back to calibrate fit/qualification.
