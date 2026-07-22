# riskmember — Dependency Rules

## Allowed imports

- agent (read)
- platform/*

## Forbidden imports

- agentfit
- qualification (imports)

## Package relationship

provides exclusion/review inputs to discovery, fit, and qualification

## Integration direction

internal

## Cycle prevention

Imports flow downward per ../../../../architecture/DEPENDENCY_MAP.md. Backward
references use events/policy versions, never imports. No import of THG_tool
source (ADR-009).
