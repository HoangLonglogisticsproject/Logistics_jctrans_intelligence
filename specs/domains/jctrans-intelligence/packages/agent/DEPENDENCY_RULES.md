# agent — Dependency Rules

## Allowed imports

- freight
- platform/postgres
- platform/tenantcontext

## Forbidden imports

- agentfit
- outreach
- qualification
- integrations/emailprovider

## Package relationship

written by agentdiscovery; read by fit/outreach/qualification via port

## Integration direction

internal

## Cycle prevention

Imports flow downward per ../../../../architecture/DEPENDENCY_MAP.md. Backward
references use events/policy versions, never imports. No import of THG_tool
source (ADR-009).
