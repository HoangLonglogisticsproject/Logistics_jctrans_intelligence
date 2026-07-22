# qualifiedlead — Contracts

## Commands

- CreateQualifiedLead(decision)
- AdvanceLead(id,state)

## Queries

- GetLead(id)
- ListLeadsForHandover(scope)

## Inputs

- QualificationDecided (Qualified)

## Outputs

- QualifiedLeadCreated v1

## Domain events

- QualifiedLeadCreated

## External contracts

- (none — internal package)

## Versioning

Contracts follow ../../../../contracts/COMPATIBILITY_POLICY.md — additive by
default; breaking changes require a new major version and a migration window.
