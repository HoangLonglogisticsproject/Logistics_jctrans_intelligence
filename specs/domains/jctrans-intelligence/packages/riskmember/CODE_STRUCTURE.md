# riskmember — Code Structure

> Proposed. **Not created in ARCH-0** (specification only).

## Proposed source paths

- internal/riskmember/

## Intended files (one cohesive reason to change each)

- `risk_member.go` — risk observation + normalized identity
- `match_risk.go` — agent↔risk match + decision
- `postgres.go` — adapter

## Public package API

- RiskStore port
- MatchAgent

## PostgreSQL adapter placement

`internal/riskmember/postgres.go` — implements the port(s) this package owns; no shared repository
package (ADR-004).

## Forbidden source placement

- no total scoring
- no qualification verdict

File/naming rules: ../../../../architecture/PACKAGE_RULES.md (no `model.go`/
`service.go`/`manager.go`; no god files).
