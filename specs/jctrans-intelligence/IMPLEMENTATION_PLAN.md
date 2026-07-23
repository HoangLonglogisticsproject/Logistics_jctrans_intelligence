# Implementation Plan

Nine delivery phases. **Not executed** in ARCH-0. Each phase: scope · packages ·
prerequisite contracts · reuse entries · acceptance tests · forbidden scope ·
completion evidence. Reuse entries reference [REUSE_CATALOG.csv](REUSE_CATALOG.csv).

Every phase's acceptance tests include, per touched package: invariant tests,
idempotency/concurrency tests, `org_id`+`workspace_id` tenant-isolation tests,
and failure tests (real Postgres for repository tests). Migrations are
forward-only, owned only here, never copied from THG_tool.

### BOOT-1 — Foundation
- **Scope:** api/worker/migrate binaries, config, health, observability, Postgres pool + migration runner, TenantContext/TenantScope, CI.
- **Packages:** platform/{tenantcontext, postgres, observability}.
- **Prereq contracts:** TenantContext, ServiceHealthProjection.
- **Reuse:** R2 dialect helpers; R1 migrator-runner design, RBAC roles, events taxonomy, WithRetry; R4 org_id-only tenant adapter.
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

### EVID-1 — Source evidence
- **Scope:** SourceEvidence contract, idempotent acceptance, immutable persistence.
- **Packages:** sourceevidence, platform/idempotency.
- **Prereq contracts:** SourceEvidence, SourceEvidenceAccepted.
- **Reuse:** R1 ApplyRunResult fenced-apply/replay design; R1 DedupHash (with new focused test → may earn R2).
- **Acceptance:** duplicate evidence → AlreadyAccepted; append-only; replay classification correct; cross-tenant isolation.
- **Forbidden:** discovery, scoring.
- **Done when:** evidence is accepted idempotently and stored immutably with correlation.

### DISC-1 — Discovery
- **Scope:** evidence normalization, Agent cleaning, deduplication, Agent/Inquiry persistence.
- **Packages:** discovery, normalization/{companydirectory, inquiryboard}.
- **Prereq contracts:** SourceEvidenceAccepted.
- **Reuse:** R2 leadDedupKey; R1 ingest ordering, filter design (with focused test).
- **Acceptance:** dedup fallback ordering (parity test); rejections/merges record typed reasons; replayable from evidence; never crawls.
- **Forbidden:** fit, outreach, any browser selector.
- **Done when:** accepted evidence yields clean canonical Agents + Inquiries with cleaning records.

### FIT-1 — Risk + Fit
- **Scope:** Risk Member interpretation, retrieval integration, Agent Fit.
- **Packages:** risk, normalization/riskmemberlist, agentfit, integrations/retrieval.
- **Prereq contracts:** SemanticSearchRequest/Result, AgentFitAssessed.
- **Reuse:** R1 scorer weights; R3 retrieval engine.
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
- **Scope:** Sales Handover, Control Center projection, Sales acknowledgement + outcome projection.
- **Packages:** handover, integrations/salescrm, platform/eventdelivery.
- **Prereq contracts:** SalesHandoverRequested/Acknowledged, SalesOutcomeRecorded.
- **Reuse:** greenfield + R3 event envelope shape + R1 relay; **retire the R4 legacy crawler bridge** as the connector cutover lands.
- **Acceptance:** batch immutable; ack gates outcome; outcome projection tolerates late/missing; calibration via policy version, not import; CRM down → batch pending.
- **Forbidden:** owning the CRM/Booking source of truth.
- **Done when:** Qualified Leads are handed over with campaign notes, acknowledged, and outcomes projected back to calibrate fit/qualification.
