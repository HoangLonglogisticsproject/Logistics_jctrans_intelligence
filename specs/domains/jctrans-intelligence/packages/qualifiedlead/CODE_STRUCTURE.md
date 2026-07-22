# qualifiedlead — Code Structure

> Proposed. **Not created in ARCH-0** (specification only).

## Proposed source paths

- internal/qualifiedlead/

## Intended files (one cohesive reason to change each)

- `qualified_lead.go` — lead entity + lifecycle state machine
- `postgres.go` — adapter

## Public package API

- QualifiedLeadStore port
- CreateQualifiedLead

## PostgreSQL adapter placement

`internal/qualifiedlead/postgres.go` — implements the port(s) this package owns; no shared repository
package (ADR-004).

## Forbidden source placement

- no creation from fit score
- no CRM record
- no handover batch

File/naming rules: ../../../../architecture/PACKAGE_RULES.md (no `model.go`/
`service.go`/`manager.go`; no god files).
