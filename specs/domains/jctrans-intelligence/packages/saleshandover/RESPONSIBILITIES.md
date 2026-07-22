# saleshandover — Responsibilities

## Purpose

Batch handover of Qualified Leads to Oversea Sales.

## Owns

- handover batch
- selected Qualified Leads
- campaign-note snapshot
- export snapshot
- handover actor and time
- acknowledgement state
- handover events

## Does not own

- the Sales CRM source of truth
- the canonical Booking record

## Invariants

- does not own the Sales CRM source of truth
- a batch is immutable once requested
- outcome tracking unblocks only after acknowledgement

## Reasons this package exists separately

- Owns the outbound handover + acknowledgement loop distinctly from lead lifecycle and CRM
