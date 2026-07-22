# JCtrans Intelligence — Specification System

Authoritative, reviewable specs for `logistics.jctrans.intelligence`. **ARCH-0:
specification only — no runtime code exists.**

Read [`../AGENTS.md`](../AGENTS.md) first.

## Layout

| Folder | Owns |
|---|---|
| [`business/`](business/) | operating model, ubiquitous language, campaign/directive model, per-stage business meaning |
| [`architecture/`](architecture/) | system context, service boundary, repo structure, package catalog + rules, dependency map, data flow/ownership, deployment, security/tenancy, failure, observability, scale, extraction, roadmap |
| [`contracts/`](contracts/) | transport-neutral cross-service semantic contracts |
| [`reuse/thg-tool-extraction/`](reuse/thg-tool-extraction/) | THG_tool reuse audit + R0–R4 catalog (`REUSE_CATALOG.csv`) |
| [`domains/jctrans-intelligence/`](domains/jctrans-intelligence/) | the domain + 14 package spec folders |
| [`decisions/`](decisions/) | ADR-001..012 |
| [`registry/`](registry/) | manifest schema + registry workflow |
| `SPEC_REGISTRY.json` | generated authority index (do not hand-edit) |

## Authority order

Correctness/security/tenancy > task scope > ADRs > package specs > architecture >
business. See `../AGENTS.md`.

## Reading paths

- **"What does this service do?"** → `business/OPERATING_MODEL.md`
- **"What are the packages and why?"** → `architecture/PACKAGE_CATALOG.md`
- **"What can we reuse from THG_tool?"** → `reuse/thg-tool-extraction/SPEC.md`
- **"Why is it built this way?"** → `decisions/`
- **"How do I add a spec?"** → `registry/README.md`

## Source audited

THG_tool (Facebook Sales Intelligence), commit pinned in
`reuse/thg-tool-extraction/SOURCE_BASELINE.md`. No THG_tool source is imported.
