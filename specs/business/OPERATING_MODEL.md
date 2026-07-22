# Operating Model

Authoritative business sequence for `logistics.jctrans.intelligence`. This is
the spine every package and contract must serve. It is **not** reducible to
"crawl → score → lead".

## The sequence

```
CEO campaign intent
  → campaign change compiled into a new immutable DirectiveRevision
  → CrawlPlan + fenced CrawlRun dispatched through the shared automation pipeline
  → discover and clean Logistics Agents (from emitted SourceEvidence)
  → assess Agent Fit (pre-outreach ranking)
  → send initial Outreach
  → track Engagement (delivery / open / reply / follow-up)
  → qualify the Agent (post-engagement decision)
  → create a Qualified Lead
  → hand over to Oversea Sales
  → receive Booking / Sales outcome feedback (calibrates fit + qualification)
```

## Where the boundaries fall

| Stage | Owned by | This service owns |
|---|---|---|
| Campaign intent, DirectiveRevision compilation | Automation Control Center (Control Plane) | an immutable `CampaignContext` projection only |
| CrawlPlan / CrawlRun dispatch, browser execution | Shared crawler runtime / `Automation_browser_connector` | correlation IDs + consumption of emitted `SourceEvidence` |
| Discovery → Fit → Outreach → Engagement → Qualification → Lead → Handover → Outcome | **This service** | the full intelligence pipeline over evidence |
| Sales CRM / Booking system of record | Sales CRM service | a local `SalesOutcome` projection only |

## Non-reductions (invariants of the model)

- An **Inquiry is a signal**, not a lead. It never auto-promotes to a Qualified
  Lead. (`inquiry`, `qualification`)
- A **high Agent Fit score is not qualification.** Fit ranks *who to contact*;
  qualification decides *who is a real lead* after engagement. (ADR-011)
- **Risk-member matching is not total qualification** — it is an exclusion /
  manual-review input. (`riskmember`)
- **Qualification is post-engagement**; it may use reply state that Fit cannot.
- **Sales outcome feeds back** to calibrate Fit and Qualification policies, but
  this service never owns the canonical Booking record. (`salesoutcome`)

## Actors

- **CEO / Campaign owner** — sets mutable campaign intent in Control Center.
- **Automation Control Plane** — compiles intent into DirectiveRevisions,
  creates CrawlPlans, dispatches fenced CrawlRuns.
- **Shared crawler runtime** — executes platform-neutral collection via a
  JCtrans source adapter, emits `SourceEvidence`.
- **This service** — the intelligence pipeline.
- **Oversea Sales** — receives Qualified Leads, returns Sales/Booking outcomes.

See `UBIQUITOUS_LANGUAGE.md` for term definitions and
`CAMPAIGN_AND_DIRECTIVE_MODEL.md` for the campaign/run separation.
