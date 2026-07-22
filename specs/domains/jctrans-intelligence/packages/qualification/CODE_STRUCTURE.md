# qualification — Code Structure

> Proposed. **Not created in ARCH-0** (specification only).

## Proposed source paths

- internal/qualification/

## Intended files (one cohesive reason to change each)

- `qualification_policy.go` — company qualification policy + version
- `qualify_agent.go` — post-engagement decision
- `human_review.go` — review/override, records why
- `postgres.go` — adapter

## Public package API

- QualificationStore port
- QualifyAgent

## PostgreSQL adapter placement

`internal/qualification/postgres.go` — implements the port(s) this package owns; no shared repository
package (ADR-004).

## Forbidden source placement

- no CRM table writes
- no fit scoring
- no lead lifecycle

File/naming rules: ../../../../architecture/PACKAGE_RULES.md (no `model.go`/
`service.go`/`manager.go`; no god files).
