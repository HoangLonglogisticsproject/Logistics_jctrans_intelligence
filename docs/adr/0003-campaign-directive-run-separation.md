# ADR-0003: Campaign / DirectiveRevision / CrawlPlan / CrawlRun separation

Status: accepted.

## Context

Campaign intent is mutable and changes continuously; execution must be stable
and auditable. The audited source has **no `DirectiveRevision`** — its `Intent`
mutates in place, so a running plan drifts when intent changes and there is no
audit of which intent produced a lead. Pre-outreach ranking and post-engagement
qualification were also conflated in prior "score → lead" thinking.

## Decision

- Four distinct concepts: **Campaign** (mutable, Control Center) →
  **DirectiveRevision** (immutable snapshot per accepted change) → **CrawlPlan**
  (immutable, from one revision) → **CrawlRun** (fenced attempts, external
  runtime). A running CrawlPlan must not mutate when the Campaign changes; future
  runs use the newest active revision.
- This service stores only an **immutable CampaignContext** projection pinned to
  one revision — never the mutable Campaign source of truth — plus the
  correlation set on every record.
- **Agent Fit (pre-outreach ranking) is separate from Qualification
  (post-engagement decision).** A high fit score never creates a Qualified Lead;
  only a `Qualified` decision does. An Inquiry is a signal, not a lead;
  risk-match is an input, not a verdict.

## Alternatives rejected

Mutable in-place directive (drift, no audit); storing the whole Campaign locally
(second source of truth); single "score → lead" step (loses the engagement
signal, floods Sales with unvetted contacts).

## Consequences

Full traceability (every lead → exact revision + rubric); two versioned policies
(fit, qualification) with separate audit trails; the Control Plane must compile
revisions and pin runs to them.
