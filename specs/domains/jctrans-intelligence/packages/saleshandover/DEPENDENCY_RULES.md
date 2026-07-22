# saleshandover — Dependency Rules

## Allowed imports

- qualifiedlead (read)
- integrations/salescrm
- platform/eventdelivery
- platform/*

## Forbidden imports

- salesoutcome (imports)
- CRM table ownership

## Package relationship

exports leads to CRM; ack unblocks salesoutcome

## Integration direction

outbound to Sales CRM

## Cycle prevention

Imports flow downward per ../../../../architecture/DEPENDENCY_MAP.md. Backward
references use events/policy versions, never imports. No import of THG_tool
source (ADR-009).
