# Data Flow

How data and correlation move through the service, end to end. Every record
carries the correlation set so any Booking traces back to its campaign revision.

## Correlation set (carried on every processed record)

`org_id`, `workspace_id`, `campaign_id`, `directive_id`, `directive_revision`,
`crawl_run_id`, `source_account`, `rubric_version`.

## Flow

```
Control Center ──DirectiveExecutionRequest──▶ campaigncontext
                                              (immutable projection)
Shared crawler ──SourceEvidence (evented)──▶ sourceevidence
                                              (immutable + accept receipt)
   │ SourceEvidenceAccepted
   ▼
agentdiscovery ──▶ agent · inquiry · riskmember   (uses freight for normalization)
   │ AgentCanonicalized / InquiryObserved / RiskMatched
   ▼
agentfit  ──(reads retrieval semantic-search contract)──▶ AgentFitAssessed
   │ recommended-for-outreach
   ▼
outreach ──OutreachRequested──▶ integrations/emailprovider
   │ OutreachDeliveryUpdated (provider callback)
   ▼
engagement (delivered/open/reply/followup) ──EngagementRecorded──▶
   │ reply / opt-out
   ▼
qualification ──QualificationDecided──▶ qualifiedlead (on Qualified)
   │ QualifiedLeadCreated
   ▼
saleshandover ──SalesHandoverRequested──▶ integrations/salescrm
   │ SalesHandoverAcknowledged
   ▼
salesoutcome ◀──SalesOutcomeRecorded── (Sales/Booking feedback)
   │ calibration (policy version bump)
   └──▶ feeds agentfit + qualification policy (via events, not imports)
```

## Plane rules

- All durable business state is PostgreSQL in the `jctrans_intelligence` schema.
- Cross-service movement (retrieval, email, CRM, control center) is via
  contracts + `platform/eventdelivery` (transactional outbox + consumer
  receipt), never shared tables (ADR-004, ADR-008).
- Retrieval reads go to the external retrieval service; no local vector table
  (ADR-007).
- Normalization is **replayable** from immutable `sourceevidence` (ADR-012): if
  a normalization rule changes, re-derive from evidence without re-crawling.
