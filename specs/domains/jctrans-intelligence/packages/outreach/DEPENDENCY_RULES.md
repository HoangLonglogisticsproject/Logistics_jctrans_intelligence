# outreach — Dependency Rules

## Allowed imports

- agent (read)
- agentfit (read/events)
- integrations/emailprovider
- platform/*

## Forbidden imports

- engagement (writes)
- a concrete email provider

## Package relationship

requests sends via provider port; engagement observes outcomes

## Integration direction

outbound to email provider

## Cycle prevention

Imports flow downward per ../../../../architecture/DEPENDENCY_MAP.md. Backward
references use events/policy versions, never imports. No import of THG_tool
source (ADR-009).
