# agent — Code Structure

> Proposed. **Not created in ARCH-0** (specification only).

## Proposed source paths

- internal/agent/

## Intended files (one cohesive reason to change each)

- `agent.go` — entity + identity invariant
- `membership.go` — membership + verification state
- `merge_agent.go` — fold two candidates into one canonical identity, keep provenance
- `capabilities.go` — known capabilities + lanes
- `postgres.go` — adapter implementing the agent port

## Public package API

- AgentStore port
- MergeAgent

## PostgreSQL adapter placement

`internal/agent/postgres.go` — implements the port(s) this package owns; no shared repository
package (ADR-004).

## Forbidden source placement

- no source payload
- no fit score
- no email provider
- no vector import

File/naming rules: ../../../../architecture/PACKAGE_RULES.md (no `model.go`/
`service.go`/`manager.go`; no god files).
