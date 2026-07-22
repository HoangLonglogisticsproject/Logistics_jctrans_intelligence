# agent — Contracts

## Commands

- UpsertAgent(candidate)
- MergeAgent(a,b)

## Queries

- GetAgent(id)
- FindByMemberIdentity(key)

## Inputs

- candidate agents from agentdiscovery

## Outputs

- canonical Agent
- AgentCanonicalized event

## Domain events

- AgentCanonicalized

## External contracts

- (none — internal package)

## Versioning

Contracts follow ../../../../contracts/COMPATIBILITY_POLICY.md — additive by
default; breaking changes require a new major version and a migration window.
