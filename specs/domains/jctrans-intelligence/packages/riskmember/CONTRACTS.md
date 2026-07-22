# riskmember — Contracts

## Commands

- RecordRiskObservation(evidence)
- MatchAgent(agent)

## Queries

- GetRiskDecision(agent_id)

## Inputs

- risk evidence (source/riskmemberlist)

## Outputs

- risk match decision + evidence

## Domain events

- RiskMatched

## External contracts

- (none — internal package)

## Versioning

Contracts follow ../../../../contracts/COMPATIBILITY_POLICY.md — additive by
default; breaking changes require a new major version and a migration window.
