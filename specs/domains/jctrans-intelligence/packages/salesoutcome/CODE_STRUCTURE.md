# salesoutcome — Code Structure

> Proposed. **Not created in ARCH-0** (specification only).

## Proposed source paths

- internal/salesoutcome/

## Intended files (one cohesive reason to change each)

- `sales_outcome.go` — outcome projection entity
- `calibration.go` — derive calibration feedback
- `postgres.go` — adapter

## Public package API

- OutcomeStore port
- RecordOutcome

## PostgreSQL adapter placement

`internal/salesoutcome/postgres.go` — implements the port(s) this package owns; no shared repository
package (ADR-004).

## Forbidden source placement

- no canonical booking
- no CRM record ownership
- no direct fit/qualification import

File/naming rules: ../../../../architecture/PACKAGE_RULES.md (no `model.go`/
`service.go`/`manager.go`; no god files).
