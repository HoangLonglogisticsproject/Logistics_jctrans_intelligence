# sourceevidence — Responsibilities

## Purpose

Immutable evidence emitted by a JCtrans source adapter, idempotently accepted.

## Owns

- source surface
- source identity
- captured time
- payload hash
- parser/adapter version
- correlation identifiers
- raw or normalized payload per retention policy
- acceptance/idempotency receipt

## Does not own

- canonical Agent
- canonical Inquiry
- Agent Fit
- Outreach
- Qualification

## Invariants

- evidence is immutable and append-only
- acceptance is idempotent by payload_hash + source_identity
- corrections are new rows, never UPDATE/DELETE

## Reasons this package exists separately

- Provides a replayable, auditable substrate for all normalization (ADR-012)
- Isolates volatile source shape from canonical models
