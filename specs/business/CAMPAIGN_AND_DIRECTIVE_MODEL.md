# Campaign and Directive Model

The settled model for how mutable campaign intent becomes fenced, immutable
execution. This separation is a **new design** — the audited source has no
`DirectiveRevision` concept (its `Intent` is mutated in place); see
`specs/reuse/thg-tool-extraction/CURRENT_CAPABILITY_MAP.md`. Recorded in
ADR-005.

## Four distinct concepts

| Concept | Mutability | Owner | Role |
|---|---|---|---|
| **Campaign** | mutable | Control Center | User-facing objective; changes continuously. |
| **DirectiveRevision** | immutable | Control Plane | Validated snapshot of intent at accept time. |
| **CrawlPlan** | immutable | Control Plane | Collection plan derived from one DirectiveRevision. |
| **CrawlRun** | append-only attempts | Crawler runtime | Fenced execution of a CrawlPlan. |

## Rules

1. A Campaign may change country, lane, cargo, source surface, fit criteria,
   outreach criteria, qualification criteria, schedule, and rubric at any time.
2. **Every accepted Campaign change creates a new immutable DirectiveRevision.**
   Nothing edits a revision in place.
3. The Control Plane creates immutable `CrawlPlan`s and fenced `CrawlRun`s from a
   **specific** DirectiveRevision.
4. **A running CrawlPlan must not mutate when the Campaign changes.** Future runs
   use the newest active DirectiveRevision.
5. This service stores only an **immutable `CampaignContext`** — the projection
   of the exact Campaign + DirectiveRevision needed to process a run's evidence.
   `CampaignContext` must never become the mutable Campaign source of truth.

## DirectiveRevision content (validated structured intent)

- origin and destination countries;
- lanes; cargo types; transport modes;
- source surfaces;
- fit criteria; qualification policy references;
- rubric versions; schedule references.

## What this service correlates

`CampaignContext` pins: `campaign_id`, `directive_id`, `directive_revision`,
selected countries/lanes/cargo/surfaces, fit-policy ref, qualification-policy
ref, rubric versions, campaign-note snapshot, and the set of `crawl_run_id`s
whose evidence it governs.

## Why fencing matters

Run fencing (`{org_id, run_id, attempt}`) ensures a stale worker's write for an
old attempt cannot corrupt a newer attempt or a revised plan. The audited
`crawlrun` package implements exactly this fence discipline and is the R2 reuse
basis for our run-correlation model — see the reuse catalog.
