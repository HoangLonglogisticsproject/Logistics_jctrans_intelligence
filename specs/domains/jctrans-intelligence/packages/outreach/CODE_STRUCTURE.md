# outreach — Code Structure

> Proposed. **Not created in ARCH-0** (specification only).

## Proposed source paths

- internal/outreach/

## Intended files (one cohesive reason to change each)

- `outreach_sequence.go` — sequence + step state
- `send_request.go` — approved send request + snapshot
- `ports.go` — narrow provider port (hexagonal, consumer-owned)
- `postgres.go` — adapter

## Public package API

- OutreachStore port
- EmailProvider port
- RequestOutreach

## PostgreSQL adapter placement

`internal/outreach/postgres.go` — implements the port(s) this package owns; no shared repository
package (ADR-004).

## Forbidden source placement

- no SMTP/provider implementation
- no engagement state
- no delivery tracking

File/naming rules: ../../../../architecture/PACKAGE_RULES.md (no `model.go`/
`service.go`/`manager.go`; no god files).
