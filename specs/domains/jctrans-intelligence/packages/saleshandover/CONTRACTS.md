# saleshandover — Contracts

## Commands

- CreateHandoverBatch(leads)
- AcknowledgeBatch(id)

## Queries

- GetBatch(id)
- ListPendingBatches(scope)

## Inputs

- QualifiedLead selection

## Outputs

- SalesHandoverRequested v1
- SalesHandoverAcknowledged v1

## Domain events

- SalesHandoverRequested
- SalesHandoverAcknowledged

## External contracts

- `SALES_HANDOVER_EVENTS` (see ../../../../contracts/SALES_HANDOVER_EVENTS.md)

## Versioning

Contracts follow ../../../../contracts/COMPATIBILITY_POLICY.md — additive by
default; breaking changes require a new major version and a migration window.
