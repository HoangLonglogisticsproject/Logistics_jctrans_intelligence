# engagement — Dependency Rules

## Allowed imports

- outreach (read)
- platform/*

## Forbidden imports

- outreach (writes)
- platform/eventdelivery as business inbox

## Package relationship

observes provider callbacks; emits engagement signal to qualification

## Integration direction

inbound provider callbacks

## Cycle prevention

Imports flow downward per ../../../../architecture/DEPENDENCY_MAP.md. Backward
references use events/policy versions, never imports. No import of THG_tool
source (ADR-009).
