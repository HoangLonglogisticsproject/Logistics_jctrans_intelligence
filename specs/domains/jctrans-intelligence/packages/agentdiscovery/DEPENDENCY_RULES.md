# agentdiscovery — Dependency Rules

## Allowed imports

- sourceevidence (read)
- agent
- freight
- campaigncontext (read)
- platform/*

## Forbidden imports

- agentfit
- outreach
- source/* DOM types

## Package relationship

reacts to accepted evidence; writes candidates to agent

## Integration direction

internal

## Cycle prevention

Imports flow downward per ../../../../architecture/DEPENDENCY_MAP.md. Backward
references use events/policy versions, never imports. No import of THG_tool
source (ADR-009).
