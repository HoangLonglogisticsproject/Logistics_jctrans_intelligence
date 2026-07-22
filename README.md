# Logistics JCtrans Intelligence

Bounded service of the **MultiPlatform Automation** platform
(customer app: `automation.multiplatform.com`).

Service key: `logistics.jctrans.intelligence`

## Status

**ARCH-0 — specification only.** No runtime Go code, migrations, crawler,
browser adapter, outreach, or embeddings exist yet. This repository currently
holds an authoritative, reviewable **specification system** under `specs/`.

## What this service is

JCtrans logistics-agent sales intelligence: it turns CEO campaign intent into
qualified freight-forwarding leads for Oversea Sales, by processing evidence
emitted from JCtrans source surfaces through discovery → fit → outreach →
engagement → qualification → handover → outcome feedback.

It is an independent bounded context. It does **not** own campaigns, the crawler
runtime, browser sessions, retrieval/embeddings, users/RBAC, or the Sales CRM —
those belong to other MultiPlatform Automation services. See
`specs/architecture/SERVICE_BOUNDARY.md`.

## Navigate the specs

- Start: [`specs/README.md`](specs/README.md)
- Business model: [`specs/business/`](specs/business/)
- Architecture & packages: [`specs/architecture/`](specs/architecture/)
- THG_tool reuse audit: [`specs/reuse/thg-tool-extraction/`](specs/reuse/thg-tool-extraction/)
- Cross-service contracts: [`specs/contracts/`](specs/contracts/)
- Package specs: [`specs/domains/jctrans-intelligence/packages/`](specs/domains/jctrans-intelligence/packages/)
- Decisions: [`specs/decisions/`](specs/decisions/)

## Source audited

Read-only source repository **THG_tool** (Facebook Sales Intelligence monolith)
was audited for reuse. The exact audited commit is pinned in
[`specs/reuse/thg-tool-extraction/SOURCE_BASELINE.md`](specs/reuse/thg-tool-extraction/SOURCE_BASELINE.md).
No THG_tool source is imported; reuse is by concept (R1) or stable contract (R3),
never by copy.

## Governance

Read [`AGENTS.md`](AGENTS.md) before editing anything.
