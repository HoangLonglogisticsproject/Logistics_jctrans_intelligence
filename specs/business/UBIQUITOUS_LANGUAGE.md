# Ubiquitous Language

Single glossary for `logistics.jctrans.intelligence`. Use these terms exactly;
do not invent technical synonyms when a business term exists.

## Critical naming rule: `Agent`

- **Business language:** `Agent` = a JCtrans freight-forwarding company / member.
- **Source code:** `Agent` may be used **only** where the bounded context is
  unambiguous (the `agent` package and its direct collaborators). Any AI/LLM
  runtime is named `AutomationAgent` or `LLMAgent` — **never** `Agent`. Do not
  use `Agent` for both a freight company and an AI runtime.

This trap is real: in the audited source, `internal/identity` is a browser
fingerprint and `internal/workspace` is a Docker browser manager — names that
mislead. We do not repeat that mistake.

## Terms

| Term | Definition | Owning package |
|---|---|---|
| **Campaign** | Mutable, user-facing business objective (country, lane, cargo, source surface, fit/qualification criteria, schedule, rubric). Owned by Control Center, **not here**. | (external) |
| **CampaignContext** | Local **immutable projection** of the exact Campaign + DirectiveRevision needed to process JCtrans intelligence. Never the mutable source of truth. | `campaigncontext` |
| **DirectiveRevision** | Immutable, validated structured intent snapshot produced when a Campaign change is accepted. Runs pin one revision. | (external; referenced) |
| **CrawlPlan** | Immutable collection plan derived from one DirectiveRevision. Does not mutate when the Campaign changes. | (external; referenced) |
| **CrawlRun** | A fenced execution of a CrawlPlan. Identified by run id + attempt + fence. | (external; referenced) |
| **SourceEvidence** | Immutable evidence emitted by a JCtrans source adapter (surface, identity, captured time, payload hash, adapter version, correlation, payload). | `sourceevidence` |
| **Logistics Agent** | Canonical JCtrans freight-forwarding company/member. | `agent` |
| **Agent Discovery** | Workflow converting SourceEvidence into validated, deduplicated canonical Agents. | `agentdiscovery` |
| **Inquiry** | Freight demand/opportunity observed on JCtrans. A **signal**, not a lead. | `inquiry` |
| **Freight Lane** | Origin→destination transport relation. | `freight` |
| **Port** | Named port, keyed by UN/LOCODE. | `freight` |
| **Cargo Profile** | Cargo type + weight/volume characteristics. | `freight` |
| **Transport Mode** | Sea / air / rail / road. | `freight` |
| **Trade Direction** | Import / export / cross-trade relative to a reference country. | `freight` |
| **Risk Member** | An entity on a JCtrans risk/blacklist surface. | `riskmember` |
| **Agent Fit** | Pre-outreach ranking decision (score + tier + recommendation + evidence + policy version). | `agentfit` |
| **Outreach** | Approved, versioned message send to a selected Agent contact. | `outreach` |
| **Engagement** | Business communication state (delivered/opened/replied/bounced/unsubscribed/opted-out/follow-up). | `engagement` |
| **Follow-up** | A scheduled subsequent outreach in a sequence, subject to stop-on-reply / stop-on-opt-out. | `engagement` |
| **Qualification** | Post-engagement business decision (Qualified / NeedsHumanReview / Nurturing / Disqualified). | `qualification` |
| **Qualified Lead** | Lifecycle of an Agent that passed qualification. | `qualifiedlead` |
| **Sales Handover** | Batch handover of Qualified Leads to Oversea Sales. | `saleshandover` |
| **Sales Outcome** | Local projection of Sales acceptance/rejection/conversion. | `salesoutcome` |
| **Booking Outcome** | Local projection of a booking reference reported by Sales. | `salesoutcome` |
| **AutomationAgent / LLMAgent** | An AI runtime. Never called `Agent`. | (as needed) |

## Correlation vocabulary

Every processed record correlates to: `campaign_id`, `directive_id`,
`directive_revision`, `crawl_run_id`, `source_account`, `rubric_version`. See
`campaigncontext` and `specs/contracts/CAMPAIGN_CONTEXT.md`.
