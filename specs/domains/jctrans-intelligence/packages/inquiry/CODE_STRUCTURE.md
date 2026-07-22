# inquiry — Code Structure

> Proposed. **Not created in ARCH-0** (specification only).

## Proposed source paths

- internal/inquiry/

## Intended files (one cohesive reason to change each)

- `inquiry.go` — inquiry entity + status
- `classify_direction.go` — import/export/cross-trade classification via freight
- `postgres.go` — adapter

## Public package API

- InquiryStore port
- RecordInquiry

## PostgreSQL adapter placement

`internal/inquiry/postgres.go` — implements the port(s) this package owns; no shared repository
package (ADR-004).

## Forbidden source placement

- no fit scoring
- no qualification
- no auto-lead creation

File/naming rules: ../../../../architecture/PACKAGE_RULES.md (no `model.go`/
`service.go`/`manager.go`; no god files).
