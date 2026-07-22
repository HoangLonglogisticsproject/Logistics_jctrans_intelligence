# System Context

`logistics.jctrans.intelligence` is one bounded service inside the
**MultiPlatform Automation** platform (customer app
`automation.multiplatform.com`). This document places it among its neighbours.

## Context diagram

```
            ┌──────────────────────────────────────────────────────────┐
            │            MultiPlatform Automation platform              │
            │                                                           │
  CEO ──▶ Automation Control Center ──(DirectiveRevision, CrawlPlan)──┐ │
            │  (owns Campaigns, users, RBAC,                          │ │
            │   scheduler, directive compiler)                        │ │
            │                                                         ▼ │
            │  Shared Crawler Runtime / Automation_browser_connector    │
            │  (owns browser sessions, run dispatch, JCtrans adapter)   │
            │            │ emits SourceEvidence + CrawlRun events        │
            │            ▼                                              │
            │  ┌────────────────────────────────────────────────────┐  │
            │  │   THIS SERVICE: logistics.jctrans.intelligence      │  │
            │  │   discovery → fit → outreach → engagement →         │  │
            │  │   qualification → lead → handover → outcome         │  │
            │  └───────┬───────────────┬───────────────┬────────────┘  │
            │          │               │               │               │
            │   Retrieval service  Email provider   Sales CRM           │
            │   (embeddings/RAG)   (outreach send)  (canonical booking) │
            └──────────────────────────────────────────────────────────┘
```

## Upstream (this service consumes)

- **Control Center** → `CampaignContext` / `DirectiveExecutionRequest` (the
  immutable directive revision this service projects).
- **Shared crawler runtime** → `CrawlRun` refs + emitted `SourceEvidence`.
- **Platform identity** → `TenantContext` (`org_id`, `workspace_id`) + service
  entitlement.

## Downstream (this service calls / emits to)

- **Retrieval service** → semantic search requests (ADR-007), never a local
  vector table.
- **Email provider** → outreach sends (via contract).
- **Sales CRM** → handover export + acknowledgement; outcome feedback in.
- **Telegram / notifications** → operator signals (optional).

## Not in scope of this service

Campaigns, users, RBAC, scheduler, browser sessions, embeddings, and the Sales
CRM/Booking system of record all live in other services. See `SERVICE_BOUNDARY.md`.
