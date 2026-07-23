# Logistics JCtrans Intelligence — Specification

The authoritative entry point. Start here. Bounded service of the
**MultiPlatform Automation** SaaS (customer app `automation.multiplatform.com`).
Service key: `logistics.jctrans.intelligence`.

**Phase: ARCH-0 (specification only).** No runtime Go, migrations, crawler,
browser adapter, outreach delivery, embeddings, or UI exist. This spec defines
what will be built.

## Reading order

1. **SPEC.md** (this) — what to build, what we don't own, the operating model.
2. [CODE_ORGANIZATION.md](CODE_ORGANIZATION.md) — how source is organized.
3. [PACKAGE_CATALOG.md](PACKAGE_CATALOG.md) — every planned package's contract.
4. [DATA_AND_CONTRACTS.md](DATA_AND_CONTRACTS.md) — data ownership + cross-service contracts.
5. [PLATFORM_INTEGRATION.md](PLATFORM_INTEGRATION.md) — how this repo fits the SaaS (transitional + target).
6. [THG_TOOL_REUSE.md](THG_TOOL_REUSE.md) + [REUSE_CATALOG.csv](REUSE_CATALOG.csv) + [SOURCE_BASELINE.md](SOURCE_BASELINE.md) — what to reuse and how.
7. [IMPLEMENTATION_PLAN.md](IMPLEMENTATION_PLAN.md) — phase-by-phase delivery.
8. [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md) — unresolved blockers.
9. [../../docs/adr/](../../docs/adr/) — the four decisions of record.

## What this service must build

Turn CEO campaign intent into qualified freight-forwarding leads for Oversea
Sales, by processing evidence emitted from JCtrans surfaces:

```text
CEO campaign intent
 → compiled into an immutable DirectiveRevision (Control Center)
 → CrawlPlan + fenced CrawlRun dispatched by the shared crawler (external)
 → discover + clean + dedupe Logistics Agents (from emitted SourceEvidence)
 → assess Agent Fit (pre-outreach ranking)
 → send approved Outreach (by country/campaign)
 → track Engagement (delivery/open/reply/bounce/opt-out/follow-up)
 → qualify the Agent (post-engagement decision)
 → create a Qualified Lead
 → hand over to Oversea Sales with campaign notes
 → receive Sales/Booking outcome feedback (calibrates fit + qualification)
```

This is **not** reducible to crawl → score → lead. An Inquiry is a signal, not a
lead; a high fit score is not qualification; risk-match is an input, not a
verdict.

## Service boundary

### Owns (canonical writer)

immutable CampaignContext projection · SourceEvidence acceptance · JCtrans
Logistics Agents · JCtrans Inquiries · freight normalization · Agent discovery,
cleaning, deduplication · Risk Member interpretation · Agent Fit (pre-outreach) ·
Outreach state and policy · Engagement state (delivery/open/reply/follow-up) ·
post-engagement Qualification · Qualified Lead lifecycle · Sales Handover (incl.
local Sales/Booking outcome projection).

### Does NOT own

organizations / workspaces / users / RBAC · the mutable Campaign · prompt
compilation · global scheduler · CrawlPlan / CrawlRun source of truth · browser
sessions · crawler runtime · JCtrans browser navigation or DOM selectors ·
embedding models or vectors · Backoffice UI · Sales CRM or Booking source of
truth · any Facebook-specific behavior.

These are referenced only through versioned contracts (see
DATA_AND_CONTRACTS.md, PLATFORM_INTEGRATION.md).

## Campaign / Directive / Run model (ADR-0003)

Four distinct concepts — the audited THG source has **no** `DirectiveRevision`
(its `Intent` mutates in place); this separation is new design:

| Concept | Mutability | Owner |
|---|---|---|
| Campaign | mutable | Control Center |
| DirectiveRevision | immutable snapshot per accepted change | Control Plane |
| CrawlPlan | immutable, derived from one revision | Control Plane |
| CrawlRun | fenced attempts | Crawler runtime (external) |

A running CrawlPlan must not mutate when the Campaign changes; future runs use
the newest active revision. This service stores only an immutable
**CampaignContext** projection pinned to one revision, plus the correlation set
carried on every record: `org_id, workspace_id, campaign_id, directive_revision,
crawl_run_id, source_account, rubric_version`.

## Ubiquitous language (essentials)

- **Agent** = a JCtrans freight-forwarding company/member. In code, `Agent` is
  used only where the context is unambiguous; any AI runtime is
  `AutomationAgent`/`LLMAgent`, never `Agent`.
- **SourceEvidence** = immutable evidence emitted by a JCtrans surface adapter.
- **Inquiry** = observed freight demand (a signal, never auto-lead).
- **Agent Fit** = pre-outreach ranking (score/tier/recommendation).
- **Qualification** = post-engagement verdict (Qualified / NeedsHumanReview /
  Nurturing / Disqualified). Only `Qualified` creates a **Qualified Lead**.
- **Risk Member** = an entity on a JCtrans risk surface; an exclusion/review
  input, not a verdict.
- **Sales Handover** = batch export of Qualified Leads to Oversea Sales, plus the
  local projection of the Sales/Booking outcome that comes back.

## Core invariants

- Every tenant record carries `org_id` + `workspace_id`; `org_id = 0` (non-
  platform) cannot access tenant data.
- One canonical writer per durable entity; no shared writable tables; no
  cross-service foreign keys (ADR-0002).
- Outbound (outreach) is approval-gated unless a campaign policy enables it.
- SourceEvidence is immutable; normalization is replayable from it.
- No browser/crawler/vector code lives in this repository (ADR-0004).
