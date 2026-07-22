# inquiry — Responsibilities

## Purpose

Freight demand or opportunity observed on JCtrans. A signal, not a lead.

## Owns

- origin/destination
- POL/POD
- cargo
- volume/weight
- transport mode
- incoterm
- posting time
- source Agent reference
- source evidence reference
- inquiry status

## Does not own

- Agent identity
- Agent Fit
- Qualification
- Qualified Lead

## Invariants

- an Inquiry is a signal and never auto-becomes a Qualified Lead
- references, never owns, the Agent

## Reasons this package exists separately

- Represents demand signals distinctly from the Agent and from any scoring/decision
