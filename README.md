# Logistics JCtrans Intelligence

Bounded service of the **MultiPlatform Automation** platform
(`automation.multiplatform.com`). Service key: `logistics.jctrans.intelligence`.

**Status: ARCH-0 — specification only.** No runtime Go, migrations, crawler,
browser adapter, outreach delivery, embeddings, or UI exist yet.

## What it is

JCtrans logistics-agent sales intelligence: turns CEO campaign intent into
qualified freight-forwarding leads for Oversea Sales, by processing evidence
emitted from JCtrans surfaces through discovery → fit → outreach → engagement →
qualification → handover → outcome feedback.

It is an independent bounded context. It does **not** own campaigns, the crawler
runtime, browser sessions, retrieval/embeddings, users/RBAC, or the Sales CRM.

## Start here

- **[specs/jctrans-intelligence/SPEC.md](specs/jctrans-intelligence/SPEC.md)** — the entry point.
- [Code organization](specs/jctrans-intelligence/CODE_ORGANIZATION.md) · [Package catalog](specs/jctrans-intelligence/PACKAGE_CATALOG.md)
- [Data & contracts](specs/jctrans-intelligence/DATA_AND_CONTRACTS.md) · [Platform integration](specs/jctrans-intelligence/PLATFORM_INTEGRATION.md)
- [THG_tool reuse](specs/jctrans-intelligence/THG_TOOL_REUSE.md) · [reuse catalog](specs/jctrans-intelligence/REUSE_CATALOG.csv) · [source baseline](specs/jctrans-intelligence/SOURCE_BASELINE.md)
- [Implementation plan](specs/jctrans-intelligence/IMPLEMENTATION_PLAN.md) · [Open questions](specs/jctrans-intelligence/OPEN_QUESTIONS.md)
- Decisions: [docs/adr/](docs/adr/) · Contracts: [contracts/](contracts/)

## Source audited

THG_tool (Facebook Sales Intelligence), authoritative baseline `origin/main`
`c362732` — see [SOURCE_BASELINE.md](specs/jctrans-intelligence/SOURCE_BASELINE.md).
No THG_tool source is imported or copied.

Governance: read [AGENTS.md](AGENTS.md) before editing.
