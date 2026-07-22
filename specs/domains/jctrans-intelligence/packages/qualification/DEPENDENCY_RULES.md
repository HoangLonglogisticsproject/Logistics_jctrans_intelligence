# qualification — Dependency Rules

## Allowed imports

- agent (read)
- agentfit (read/events)
- inquiry (read)
- engagement (read/events)
- riskmember (read)
- platform/*

## Forbidden imports

- integrations/salescrm writes
- qualifiedlead (imports)

## Package relationship

consumes engagement+fit+risk; emits decision to qualifiedlead

## Integration direction

internal

## Cycle prevention

Imports flow downward per ../../../../architecture/DEPENDENCY_MAP.md. Backward
references use events/policy versions, never imports. No import of THG_tool
source (ADR-009).
