# Service Boundary

The exact line between what `logistics.jctrans.intelligence` owns and what it
only references. Enforced by ADR-001 (polyrepo bounded service) and ADR-004
(no shared writable database).

## This service OWNS (canonical writer)

- immutable `CampaignContext` revisions (local projection);
- JCtrans `SourceEvidence`;
- Logistics `Agent` profiles, capabilities, lanes;
- JCtrans `Inquiry` records;
- `freight` normalized values (ports, lanes, cargo) it derives;
- `RiskMember` observations + match evidence;
- `AgentFit` assessments;
- `Outreach` sequence state;
- `Engagement` events;
- `Qualification` decisions;
- `QualifiedLead` lifecycle;
- `SalesHandover` records;
- local `SalesOutcome` projections;
- domain-event delivery state (`platform/eventdelivery`);
- local job/run correlation state.

## This service REFERENCES but does NOT own

| Concern | Owner | How referenced |
|---|---|---|
| Campaign (mutable source of truth) | Control Center | `campaign_id` in CampaignContext |
| DirectiveRevision, CrawlPlan | Control Plane | ids in CampaignContext |
| Users, RBAC, service entitlement | Platform identity | `TenantContext` contract |
| Organizations, workspaces | Platform identity | `org_id`, `workspace_id` |
| Prompt compilation | Control Center | not referenced (opaque) |
| Global scheduler / dispatch | Control Plane | consumes CrawlRun events only |
| Browser sessions / credentials | Shared connector | never referenced |
| Shared crawler runtime | Shared connector | consumes emitted evidence |
| Embedding models / vectors / indexes | Retrieval service | semantic-search contract |
| Facebook entities | THG_tool (separate product) | never referenced |
| Sales CRM / canonical Booking | Sales CRM service | handover + outcome contracts |

## Boundary rules

- No cross-service foreign keys; no cross-service writes; no direct reads of
  another service's tables (including retrieval vector tables). ADR-004.
- Backward "feedback" (outcome → fit/qualification calibration) flows as events
  and policy versions, never as imports. See `DEPENDENCY_MAP.md`.
- The crawler and retrieval are consumed only through versioned contracts in
  `specs/contracts/`.
