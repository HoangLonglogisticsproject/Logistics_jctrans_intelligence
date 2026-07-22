# engagement — Code Structure

> Proposed. **Not created in ARCH-0** (specification only).

## Proposed source paths

- internal/engagement/

## Intended files (one cohesive reason to change each)

- `engagement.go` — engagement state entity
- `record_reply.go` — apply reply/opt-out; stop sequence
- `schedule_followup.go` — compute follow-up-due from timestamps + state
- `postgres.go` — adapter

## Public package API

- EngagementStore port
- RecordDelivery
- ScheduleFollowup

## PostgreSQL adapter placement

`internal/engagement/postgres.go` — implements the port(s) this package owns; no shared repository
package (ADR-004).

## Forbidden source placement

- no sending
- no provider impl
- must not be named inbox

File/naming rules: ../../../../architecture/PACKAGE_RULES.md (no `model.go`/
`service.go`/`manager.go`; no god files).
