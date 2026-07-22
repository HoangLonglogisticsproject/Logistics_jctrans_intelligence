# salesoutcome — Contracts

## Commands

- RecordOutcome(update)
- EmitCalibration(scope)

## Queries

- GetOutcome(lead_id)
- GetCalibrationSignal(policy)

## Inputs

- SalesOutcomeRecorded v1

## Outputs

- calibration signal (policy version bump input)

## Domain events

- (consumes) SalesOutcomeRecorded

## External contracts

- `SALES_HANDOVER_EVENTS` (see ../../../../contracts/SALES_HANDOVER_EVENTS.md)

## Versioning

Contracts follow ../../../../contracts/COMPATIBILITY_POLICY.md — additive by
default; breaking changes require a new major version and a migration window.
