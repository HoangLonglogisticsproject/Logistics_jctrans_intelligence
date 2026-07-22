# agentdiscovery — Code Structure

> Proposed. **Not created in ARCH-0** (specification only).

## Proposed source paths

- internal/agentdiscovery/

## Intended files (one cohesive reason to change each)

- `discover.go` — evidence→candidate workflow orchestration
- `normalize.go` — profile/contact/lane normalization
- `dedup.go` — URL-first dedup identity (R2 basis)
- `scope_filter.go` — campaign-scope filtering
- `cleaning_record.go` — typed rejection/merge evidence
- `postgres.go` — adapter

## Public package API

- DiscoverFromEvidence

## PostgreSQL adapter placement

`internal/agentdiscovery/postgres.go` — implements the port(s) this package owns; no shared repository
package (ADR-004).

## Forbidden source placement

- no scheduler
- no crawler
- no scorer
- no fburl-style DOM routing

File/naming rules: ../../../../architecture/PACKAGE_RULES.md (no `model.go`/
`service.go`/`manager.go`; no god files).
