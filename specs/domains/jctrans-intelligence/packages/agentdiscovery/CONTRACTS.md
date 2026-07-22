# agentdiscovery — Contracts

## Commands

- DiscoverFromEvidence(accepted)

## Queries

- GetCleaningRecord(evidence_id)

## Inputs

- SourceEvidenceAccepted

## Outputs

- candidate Agents → agent
- cleaning records

## Domain events

- (consumes) SourceEvidenceAccepted

## External contracts

- (none — internal package)

## Versioning

Contracts follow ../../../../contracts/COMPATIBILITY_POLICY.md — additive by
default; breaking changes require a new major version and a migration window.
