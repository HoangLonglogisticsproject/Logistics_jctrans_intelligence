# ADR-001: Polyrepo bounded-service boundary

Status: **accepted** (ARCH-0).

## Context

`logistics.jctrans.intelligence` is a distinct bounded context within
MultiPlatform Automation. THG_tool is a separate product (Facebook Sales
Intelligence) with its own remote and its own release cadence. The prompt
forbids submodules and cross-repo source imports.

## Decision

This service lives in its **own repository** (`Logistics_jctrans_intelligence`),
independent of THG_tool. No Git submodule, no cross-repository source import, no
shared build. Reuse from THG_tool is by concept (R1) or stable contract (R3),
never by import (ADR-009).

## Alternatives considered and rejected

- **Monorepo with THG_tool** — rejected: couples release cadence, drags the
  Facebook product's dependency graph, and violates the bounded-context and
  no-import constraints.
- **Shared library extracted from THG_tool** — rejected here as a *default*: a
  shared lib created only to defer an ownership decision is forbidden. A genuine
  shared platform library may emerge later, but must earn it (EXTRACTION_CRITERIA).
- **Git submodule of THG_tool** — rejected: explicitly forbidden; creates a
  source-import coupling.

## Consequences

- Clean dependency boundary; independent CI, versioning, and deployment.
- Reuse requires re-authoring (R1/R2) or contracts (R3) — more up-front work,
  but no hidden coupling.

## Migration impact

None (new repo). Future shared code goes to a *new* shared repo, never into
THG_tool.

## Reversal conditions

Reverse only if the two products merge organizationally and a monorepo's
tooling benefits outweigh the coupling — not anticipated.

## Related

Package specs: all. Reuse entries: entire `REUSE_CATALOG.csv`. See ADR-009.
