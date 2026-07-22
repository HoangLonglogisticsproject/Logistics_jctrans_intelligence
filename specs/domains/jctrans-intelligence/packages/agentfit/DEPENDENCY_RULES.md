# agentfit — Dependency Rules

## Allowed imports

- agent (read)
- inquiry (read)
- riskmember (read)
- freight
- integrations/retrieval
- platform/*

## Forbidden imports

- qualification
- outreach
- pgvector

## Package relationship

reads agent/inquiry/risk + retrieval; emits assessment consumed by outreach/qualification

## Integration direction

internal + outbound retrieval

## Cycle prevention

Imports flow downward per ../../../../architecture/DEPENDENCY_MAP.md. Backward
references use events/policy versions, never imports. No import of THG_tool
source (ADR-009).
