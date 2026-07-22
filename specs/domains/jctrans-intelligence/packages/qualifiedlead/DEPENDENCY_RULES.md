# qualifiedlead — Dependency Rules

## Allowed imports

- qualification (events)
- platform/*

## Forbidden imports

- agentfit
- saleshandover (imports)

## Package relationship

created from a Qualified decision; read by saleshandover

## Integration direction

internal

## Cycle prevention

Imports flow downward per ../../../../architecture/DEPENDENCY_MAP.md. Backward
references use events/policy versions, never imports. No import of THG_tool
source (ADR-009).
