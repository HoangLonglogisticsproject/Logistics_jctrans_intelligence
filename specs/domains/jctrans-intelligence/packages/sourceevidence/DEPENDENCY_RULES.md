# sourceevidence — Dependency Rules

## Allowed imports

- platform/idempotency
- platform/postgres
- platform/tenantcontext
- campaigncontext (read)

## Forbidden imports

- agent
- inquiry
- agentfit
- source/* DOM types

## Package relationship

consumes evidence, emits accepted event to agentdiscovery

## Integration direction

inbound from source adapters (connector)

## Cycle prevention

Imports flow downward per ../../../../architecture/DEPENDENCY_MAP.md. Backward
references use events/policy versions, never imports. No import of THG_tool
source (ADR-009).
