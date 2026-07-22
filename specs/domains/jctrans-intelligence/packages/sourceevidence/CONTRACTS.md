# sourceevidence — Contracts

## Commands

- AcceptEvidence(evidence)

## Queries

- GetEvidence(evidence_id)
- ListEvidenceForRun(crawl_run_id)

## Inputs

- SourceEvidence v1

## Outputs

- SourceEvidenceAccepted v1
- acceptance receipt

## Domain events

- SourceEvidenceAccepted

## External contracts

- `SOURCE_EVIDENCE` (see ../../../../contracts/SOURCE_EVIDENCE.md)

## Versioning

Contracts follow ../../../../contracts/COMPATIBILITY_POLICY.md — additive by
default; breaking changes require a new major version and a migration window.
