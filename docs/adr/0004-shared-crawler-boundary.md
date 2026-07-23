# ADR-0004: Shared crawler boundary and external platform capabilities

Status: accepted.

## Context

The audited crawler is Facebook-and-Chrome-extension-bound end to end; its
neutral lifecycle seam (adapter registry, session state machine, pull/CAS/lease
outbox contract) exists but is bypassed on the hot path. Retrieval is already a
clean tenant-first engine but not deployed as a service. This service must not
regain crawler or vector ownership through the back door (e.g. `source/*`
packages).

## Decision

- **Browser collection is outside this repository.** `Automation_browser_connector`
  owns browser sessions, readiness, DOM/network understanding, navigation,
  pagination, virtual scrolling, throttling, heartbeat, progress, cancellation,
  and JCtrans collection adapters. **No package in this repo contains browser
  selectors, browser-session logic, or crawler orchestration.**
- This repo owns only **evidence normalization** (`normalization/*`): interpret
  JCtrans source schemas and produce Agent/Inquiry/Risk candidates. World-Port
  resolution is reference data in `freight`, not a source adapter.
- **Retrieval/embeddings are an external platform** (`Automation_retrieval_platform`),
  consumed via `SemanticSearchRequest/Result`. No local vector table, no
  pgvector import.
- **Durable run/fence** is a Control-Plane capability consumed as `CrawlRunRef`
  (R3); its transaction/invariant design informs `platform/idempotency` (R1).
  There is no local run package.
- **Transition:** until the shared services exist, explicit **R4 anti-corruption
  adapters** bridge to THG_tool's legacy runtime — never source imports — each
  with a rollback and an exit condition (retire on connector/tenant cutover).

## Alternatives rejected

Copying the crawler core here (drags FB/CDP coupling, duplicates a shared
runtime); embedding pgvector locally (violates ADR-0002); keeping ambiguous
`source/*` packages (silently regains crawler ownership).

## Consequences

This is a pure data/intelligence service — no Chrome, no CDP, no vectors. A
JCtrans adapter is built in the shared connector; this repo consumes its emitted
evidence. R4 adapters are tracked to deletion.
