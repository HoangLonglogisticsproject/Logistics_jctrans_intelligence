# freight — Dependency Rules

## Allowed imports

- stdlib only

## Forbidden imports

- every other package (freight is a leaf)

## Package relationship

imported by inquiry, agentfit, agentdiscovery; imports nothing

## Integration direction

internal (leaf)

## Cycle prevention

Imports flow downward per ../../../../architecture/DEPENDENCY_MAP.md. Backward
references use events/policy versions, never imports. No import of THG_tool
source (ADR-009).
