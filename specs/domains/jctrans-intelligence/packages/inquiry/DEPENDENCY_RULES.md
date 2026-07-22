# inquiry — Dependency Rules

## Allowed imports

- freight
- agent (read)
- platform/*

## Forbidden imports

- agentfit
- qualification
- outreach

## Package relationship

feeds signals to agentfit and qualification via read/events

## Integration direction

internal

## Cycle prevention

Imports flow downward per ../../../../architecture/DEPENDENCY_MAP.md. Backward
references use events/policy versions, never imports. No import of THG_tool
source (ADR-009).
