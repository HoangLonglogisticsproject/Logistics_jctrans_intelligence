# campaigncontext — Code Structure

> Proposed. **Not created in ARCH-0** (specification only).

## Proposed source paths

- internal/campaigncontext/

## Intended files (one cohesive reason to change each)

- `campaign_context.go` — context entity + immutability invariant
- `directive_revision.go` — directive/revision reference + pinning
- `intent_snapshot.go` — normalized selected countries/lanes/cargo/surfaces
- `project_context.go` — projection command from a directive execution request
- `postgres.go` — adapter implementing the campaigncontext port

## Public package API

- ContextStore port
- ProjectCampaignContext

## PostgreSQL adapter placement

`internal/campaigncontext/postgres.go` — implements the port(s) this package owns; no shared repository
package (ADR-004).

## Forbidden source placement

- no prompt compiler
- no scheduler
- no mutable campaign store

File/naming rules: ../../../../architecture/PACKAGE_RULES.md (no `model.go`/
`service.go`/`manager.go`; no god files).
