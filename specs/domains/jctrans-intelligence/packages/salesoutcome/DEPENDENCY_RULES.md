# salesoutcome — Dependency Rules

## Allowed imports

- saleshandover (read)
- integrations/salescrm
- platform/*

## Forbidden imports

- agentfit (import)
- qualification (import)

## Package relationship

projects CRM outcomes; calibrates fit/qualification via policy versions + events

## Integration direction

inbound from Sales CRM

## Cycle prevention

Imports flow downward per ../../../../architecture/DEPENDENCY_MAP.md. Backward
references use events/policy versions, never imports. No import of THG_tool
source (ADR-009).
