# agentfit — Contracts

## Commands

- AssessFit(agent,policy)

## Queries

- GetFit(agent_id,campaign_id)

## Inputs

- agent, inquiry, risk decision, SemanticSearchResult

## Outputs

- AgentFitAssessed event

## Domain events

- AgentFitAssessed

## External contracts

- `RETRIEVAL_CONTRACT` (see ../../../../contracts/RETRIEVAL_CONTRACT.md)

## Versioning

Contracts follow ../../../../contracts/COMPATIBILITY_POLICY.md — additive by
default; breaking changes require a new major version and a migration window.
