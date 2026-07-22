# outreach — Responsibilities

## Purpose

Approved, versioned message sends to selected Agents.

## Owns

- approved template reference
- template version
- country/campaign-specific message snapshot
- recipient selection
- send request
- sequence state
- provider message reference
- send status

## Does not own

- a generic email provider (internal)
- delivery/open/reply state (engagement owns it)

## Invariants

- never implements an email provider internally
- uses approved, versioned templates
- the sent message is snapshotted
- approval-gated unless campaign policy enables execution

## Reasons this package exists separately

- Owns sequencing + what-was-sent, cleanly separated from provider infra and from engagement observation
