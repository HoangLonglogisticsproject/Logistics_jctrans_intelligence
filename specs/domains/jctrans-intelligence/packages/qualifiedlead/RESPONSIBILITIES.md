# qualifiedlead — Responsibilities

## Purpose

Lifecycle of an Agent that has passed qualification.

## Owns

- qualified lead lifecycle
- lead state transitions

## Does not own

- the qualification decision (qualification owns it)
- handover batch
- CRM record

## Invariants

- created only by a Qualified decision, never by a high fit score (ADR-011)
- one active lead per agent per campaign

## Reasons this package exists separately

- Owns the lead as a first-class lifecycle object, distinct from the decision that created it
