# qualification — Contracts

## Commands

- QualifyAgent(agent,policy)
- RecordReview(agent,decision)

## Queries

- GetQualification(agent_id,campaign_id)

## Inputs

- agent, fit evidence, inquiry, engagement, risk decision, policy

## Outputs

- QualificationDecided v1

## Domain events

- QualificationDecided

## External contracts

- (none — internal package)

## Versioning

Contracts follow ../../../../contracts/COMPATIBILITY_POLICY.md — additive by
default; breaking changes require a new major version and a migration window.
