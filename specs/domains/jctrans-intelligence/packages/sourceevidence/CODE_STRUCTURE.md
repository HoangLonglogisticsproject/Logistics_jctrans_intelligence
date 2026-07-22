# sourceevidence — Code Structure

> Proposed. **Not created in ARCH-0** (specification only).

## Proposed source paths

- internal/sourceevidence/

## Intended files (one cohesive reason to change each)

- `evidence.go` — immutable evidence entity + payload hash
- `accept_evidence.go` — idempotent acceptance command + receipt classification
- `retention.go` — raw-vs-normalized retention policy
- `postgres.go` — append-only adapter implementing the evidence port

## Public package API

- EvidenceStore port
- AcceptEvidence

## PostgreSQL adapter placement

`internal/sourceevidence/postgres.go` — implements the port(s) this package owns; no shared repository
package (ADR-004).

## Forbidden source placement

- no canonical Agent/Inquiry model
- no scoring
- no crawler

File/naming rules: ../../../../architecture/PACKAGE_RULES.md (no `model.go`/
`service.go`/`manager.go`; no god files).
