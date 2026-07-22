# ADR-002: Modular monolith inside the service

Status: **accepted** (ARCH-0).

## Context

The service has many packages but one team and one database. Premature
microservices would multiply operational cost without evidence.

## Decision

Implement as a **Go modular monolith**: one module, business-domain packages
under `internal/`, and independently deployable binaries (`jctrans-api`,
`jctrans-worker`, `jctrans-migrate`) built from the same module. No internal
microservices until the evidence bar in `EXTRACTION_CRITERIA.md` (ADR-010) is met.

## Alternatives considered and rejected

- **Microservices per bounded package** — rejected: no scale/cadence/failure
  evidence yet; a large folder is not an extraction reason.
- **Single binary (api+worker+migrate in one)** — rejected: API and worker have
  different scale profiles; migration must run as an isolated job.

## Consequences

- Simple deploys, in-process calls, one schema, easy refactors across packages.
- Requires disciplined package boundaries (ADR-003, PACKAGE_RULES) so the
  monolith stays modular and extraction stays cheap later.

## Migration impact

None now. Extraction later follows ADR-010 with a contract already in
`specs/contracts/`.

## Reversal conditions

Extract a package to a service only when ≥2 independent triggers hold with
evidence (ADR-010).

## Related

Package specs: all. Reuse: `crawlrun` (R2) underpins the worker.
`DEPLOYMENT_TOPOLOGY.md`.
