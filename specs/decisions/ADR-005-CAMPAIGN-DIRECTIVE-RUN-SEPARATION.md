# ADR-005: Campaign / DirectiveRevision / CrawlPlan / CrawlRun separation

Status: **accepted** (ARCH-0).

## Context

Campaign intent is mutable and changes continuously; execution must be stable and
auditable. The audited source has **no `DirectiveRevision`** — its `Intent` is
mutated in place, so a running plan can drift when intent changes. That is the
anti-pattern to fix.

## Decision

Four distinct concepts: **Campaign** (mutable, Control Center) →
**DirectiveRevision** (immutable snapshot per accepted change) → **CrawlPlan**
(immutable, derived from one revision) → **CrawlRun** (fenced attempts). A
running CrawlPlan **must not mutate** when the Campaign changes; future runs use
the newest active revision. This service stores only an **immutable
`CampaignContext`** projection and never the mutable Campaign.

## Alternatives considered and rejected

- **Mutable directive edited in place** (the audited `Intent`) — rejected:
  running plans drift; no audit of what intent produced a lead.
- **Store the whole Campaign locally** — rejected: makes this service a second
  source of truth; violates ADR-001/004.

## Consequences

- Full traceability: every lead → exact revision + rubric.
- Requires the Control Plane to compile revisions and pin runs to them.

## Migration impact

Defines `campaigncontext` + `CAMPAIGN_CONTEXT`/`DIRECTIVE_EXECUTION_REQUEST`
contracts. This is **new design (R1)**, informed by the `crawlrun` fence.

## Reversal conditions

None; core to the operating model.

## Related

`campaigncontext` package. Contracts: CampaignContext, DirectiveExecutionRequest,
CrawlPlan, CrawlRunRef, RunFence. ADR-012.
