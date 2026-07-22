# freight — Code Structure

> Proposed. **Not created in ARCH-0** (specification only).

## Proposed source paths

- internal/freight/

## Intended files (one cohesive reason to change each)

- `port.go` — port + UN/LOCODE
- `lane.go` — freight lane
- `cargo.go` — cargo type + weight/volume
- `transport_mode.go` — sea/air/rail/road
- `direction.go` — trade direction classification
- `unlocode.go` — UN/LOCODE lookup

## Public package API

- pure functions + value types

## PostgreSQL adapter placement

`(none — reference data only)` — implements the port(s) this package owns; no shared repository
package (ADR-004).

## Forbidden source placement

- no persistence orchestration
- no outreach
- no qualification
- no crawler
- no vector

File/naming rules: ../../../../architecture/PACKAGE_RULES.md (no `model.go`/
`service.go`/`manager.go`; no god files).
