# ADR-0001: Bounded modular monolith, business-first packages

Status: accepted.

## Context

`logistics.jctrans.intelligence` is a distinct bounded context in MultiPlatform
Automation. THG_tool is a separate product. The audited source shows the failure
modes to avoid: god packages (`models.go` holding everything), naming traps
(`identity`=fingerprint, `workspace`=docker), and layer folders that scatter a
capability across four directories.

## Decision

- **Own repository**, independent of THG_tool — no submodule, no cross-repo
  source import.
- **Go modular monolith**: one module, business-domain packages under
  `internal/`, three binaries (`jctrans-api`, `jctrans-worker`,
  `jctrans-migrate`) from one module. No internal microservices.
- **Business-first packages**, each owning its model, policy, and Postgres
  adapter. No global `models/services/repositories/handlers` folders; no
  `common/shared/utils/core` dumping grounds; no shared package before two real
  consumers. Files named after concepts, not `model.go`/`service.go`.
- **Extraction bar:** a package leaves the monolith only with ≥2 evidence-backed
  triggers (independent scale + cadence + DB ownership + failure boundary +
  stable contract + team + compliance). A large folder is never a reason.
- Package responsibility is documented in Go `doc.go` next to code once
  implementation starts; ARCH-0 documents it in PACKAGE_CATALOG.md only.

## Alternatives rejected

Monorepo with THG_tool (couples releases, drags FB deps); layered architecture
(hides capability boundaries, invites god files); microservices per package (no
scale/cadence/failure evidence).

## Consequences

Clean boundary, in-process calls, one schema, cheap refactors — at the cost of
disciplined package boundaries enforced by the approval gate
(CODE_ORGANIZATION.md).
