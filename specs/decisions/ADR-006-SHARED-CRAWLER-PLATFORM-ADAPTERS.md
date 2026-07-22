# ADR-006: Shared crawler core with platform-specific adapters

Status: **accepted** (ARCH-0).

## Context

The audit confirmed the crawler is Facebook-and-Chrome-extension-bound end to
end, but the *lifecycle scaffolding* (adapter registry, session state machine,
pull/CAS/lease outbox contract) is neutral — just bypassed on the hot path. The
crawler must not be copied into this service merely because its behaviour
resembles Facebook.

## Decision

The crawler/browser runtime is **not owned by this service**. It belongs to the
future shared `Automation_browser_connector` (or the legacy THG runtime during
transition, ADR-009). The crawler core is platform-neutral (receive plan →
validate/fence → verify readiness → choose adapter → bounded collection → emit
observations → heartbeat/progress/result → stop safely); **JCtrans and Facebook
share lifecycle concepts, never selectors/parsers/stop-conditions/account
policy/scoring.** This service owns only `CampaignContext` correlation and the
intelligence derived from emitted `SourceEvidence`.

## Alternatives considered and rejected

- **Copy the crawler core here** — rejected: it is FB/CDP-bound; copying drags
  R0 coupling and duplicates a runtime that should be shared.
- **This service drives the browser** — rejected: violates the boundary; this is
  a data/intelligence service with no Chrome/CDP.

## Consequences

- This service consumes evidence via contract; a JCtrans adapter is built in the
  shared connector.
- Until the shared connector exists, an R4 bridge translates legacy crawler
  output to `SourceEvidence`/`CrawlRun` contracts.

## Migration impact

CONN-1 realizes the connector contracts and retires the R4 bridge. Open
questions RQ-2, RQ-4.

## Reversal conditions

None; the crawler is external by design.

## Related

`source/*`, `integrations/browserconnector`. Contracts: CrawlPlan, CrawlRunRef,
RunFence, SourceEvidence. Reuse: connector contract (R3), adapter registry (R3),
legacy bridge (R4), FB selectors (R0). ADR-009.
