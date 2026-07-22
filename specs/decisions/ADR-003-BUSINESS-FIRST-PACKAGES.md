# ADR-003: Business-domain-first package organization

Status: **accepted** (ARCH-0).

## Context

The audited source shows the failure mode to avoid: god packages
(`internal/models/models.go` holding roles + leads + everything) and naming
traps (`identity` = fingerprint, `workspace` = docker). Layer-folder
organization (`models/services/repositories/handlers`) scatters one capability
across four folders.

## Decision

Organize packages by **business capability**, each owning its model, policy, and
PostgreSQL adapter. **No** global `models`/`services`/`repositories`/`handlers`
layer folders. **No** `common`/`shared`/`utils`/`core` dumping grounds. Files
are named after concepts/behaviour, not `model.go`/`service.go`/`manager.go`.
Rules in `PACKAGE_RULES.md`.

## Alternatives considered and rejected

- **Layered architecture (technical folders)** — rejected: hides capability
  boundaries, invites god files, couples unrelated changes.
- **A `shared` kernel package** — rejected: becomes a dumping ground; every
  helper gets a named neutral owner instead.

## Consequences

- A change to one capability touches one package.
- More packages, each small and cohesive; enforced by a future package-smell
  check (R1 rewrite of the audit's `check_component_structure.py`).

## Migration impact

None now (no code). Shapes the proposed tree in `REPOSITORY_STRUCTURE.md`.

## Reversal conditions

None anticipated; this is a foundational constraint.

## Related

Package specs: all. `PACKAGE_RULES.md`, `PACKAGE_CATALOG.md` (rejected proposals).
