# saleshandover — Code Structure

> Proposed. **Not created in ARCH-0** (specification only).

## Proposed source paths

- internal/saleshandover/

## Intended files (one cohesive reason to change each)

- `handover_batch.go` — immutable batch + selected leads + snapshot
- `acknowledge.go` — ack state transition
- `postgres.go` — adapter

## Public package API

- HandoverStore port
- CreateHandoverBatch

## PostgreSQL adapter placement

`internal/saleshandover/postgres.go` — implements the port(s) this package owns; no shared repository
package (ADR-004).

## Forbidden source placement

- no CRM source of truth
- no canonical booking

File/naming rules: ../../../../architecture/PACKAGE_RULES.md (no `model.go`/
`service.go`/`manager.go`; no god files).
