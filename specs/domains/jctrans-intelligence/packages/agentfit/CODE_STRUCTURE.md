# agentfit — Code Structure

> Proposed. **Not created in ARCH-0** (specification only).

## Proposed source paths

- internal/agentfit/

## Intended files (one cohesive reason to change each)

- `fit_policy.go` — campaign fit policy + rubric version
- `assess_fit.go` — deterministic scoring + tiering
- `evidence.go` — which signals drove the score
- `postgres.go` — adapter

## Public package API

- FitStore port
- AssessFit

## PostgreSQL adapter placement

`internal/agentfit/postgres.go` — implements the port(s) this package owns; no shared repository
package (ADR-004).

## Forbidden source placement

- no qualification verdict
- no pgvector import
- no outreach send

File/naming rules: ../../../../architecture/PACKAGE_RULES.md (no `model.go`/
`service.go`/`manager.go`; no god files).
