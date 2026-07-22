# campaigncontext — Dependency Rules

## Allowed imports

- platform/tenantcontext
- platform/postgres
- integrations/controlcenter

## Forbidden imports

- any L1-L7 business package
- HTTP handlers
- vendor SDKs

## Package relationship

read by every business package for scope + correlation; imports no business package

## Integration direction

inbound from Control Center

## Cycle prevention

Imports flow downward per ../../../../architecture/DEPENDENCY_MAP.md. Backward
references use events/policy versions, never imports. No import of THG_tool
source (ADR-009).
