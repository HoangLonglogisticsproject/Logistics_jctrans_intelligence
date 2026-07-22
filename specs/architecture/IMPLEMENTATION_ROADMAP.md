# Implementation Roadmap

Phases defined, **not executed** (ARCH-0 is specification only). Each phase lists
scope, prerequisite specs, packages, contracts, THG_tool reuse entries,
migrations, acceptance tests, rollback, forbidden scope, and completion evidence.

| Phase | Scope | Packages | Key contracts | Reuse | Forbidden scope |
|---|---|---|---|---|---|
| **ARCH-0** | Architecture, package, contract, reuse specification (this) | — (specs only) | all (specified) | classification only | any runtime code / migration |
| **BOOT-1** | Repo foundation, CI, config, health, Postgres connection, migration runner, spec validation | platform/postgres, platform/observability, platform/tenantcontext | TenantContext, ServiceHealthProjection | dialect+migrator (R2), spec tooling (R2), event shape (R3), taxonomy (R1) | business logic |
| **DOM-1** | Freight, Agent, Inquiry, CampaignContext primitives | freight, agent, inquiry, campaigncontext | CampaignContext, DirectiveExecutionRequest | freight (new), lifecycle (R1) | evidence intake, scoring |
| **EVID-1** | SourceEvidence contract, idempotent accept, immutable persistence | sourceevidence, platform/idempotency | SourceEvidence(+Accepted) | DedupHash (R2) | discovery, scoring |
| **DISC-1** | Agent discovery, normalization, dedup, cleaning | agentdiscovery | — | leadDedupKey (R2), filter (R2), ingest ordering (R1) | fit, outreach |
| **RISK-1** | Risk Member normalization + match decisions | riskmember | — | R1 | qualification verdict |
| **FIT-1** | Agent Fit policy, evidence, pre-outreach assessment | agentfit | AgentFitAssessed, RETRIEVAL_CONTRACT | scorer (R1), retrieval (R3) | qualification, outreach send |
| **OUTR-1** | Outreach sequence + email-provider integration | outreach, integrations/emailprovider | OUTREACH_PROVIDER_CONTRACT | ports template (R1) | engagement tracking |
| **ENG-1** | Delivery/Open/Reply/Follow-up lifecycle | engagement | EngagementRecorded | ledger/lifecycle (R1) | qualification decision |
| **QUAL-1** | Post-engagement qualification + human review | qualification | QualificationDecided | override idiom (R1); greenfield | lead lifecycle, CRM |
| **LEAD-1** | Qualified Lead lifecycle | qualifiedlead | QualifiedLeadCreated | lifecycle (R1); greenfield | handover |
| **HAND-1** | Sales handover + Control Center projection | saleshandover, platform/eventdelivery | SalesHandover events | relay (R1), event shape (R3); greenfield | CRM source of truth |
| **OUTC-1** | Sales/Booking outcome feedback projection | salesoutcome | SalesOutcomeRecorded | greenfield + R3 | canonical booking |
| **CONN-1** | Shared browser-connector integration + JCtrans source adapters; retire R4 crawler bridge | source/*, integrations/browserconnector | CrawlPlan, CrawlRunRef, RunFence, SourceEvidence | connector contract (R3), adapter registry (R3); retire R4 | crawler ownership |

## Per-phase requirements (applies to every phase)

- **Prerequisite specs:** the phase's package specs + contracts must be merged.
- **Migrations:** owned only by this repo; forward-only; no copied THG migrations.
- **Acceptance tests:** unit + invariant + repo-integration (real Postgres) +
  contract + tenant-isolation + concurrency/idempotency + failure (per package
  `TEST_STRATEGY.md`); R2 items add parity tests (`PARITY_TEST_PLAN.md`).
- **Rollback:** each phase is feature-flaggable; R4 adapters have explicit
  rollback + exit conditions (`../reuse/thg-tool-extraction/ROLLOUT.md`).
- **Completion evidence:** CSV reuse rows advance `classified → realized`; the
  spec registry regenerates cleanly; CI green.

## Sequencing note

`platform/jobruntime` (fence + ApplyRunResult + retry, R2) is realized alongside
EVID-1 and underpins every run-correlated write through CONN-1.
