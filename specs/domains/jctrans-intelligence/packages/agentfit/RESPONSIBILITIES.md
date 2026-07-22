# agentfit — Responsibilities

## Purpose

Pre-outreach ranking decision (who to contact, in what priority).

## Owns

- fit score
- tier (Hot/Warm/Cold)
- recommended-for-outreach decision
- evidence
- policy/rubric version

## Does not own

- Qualification
- Qualified Lead
- outreach send
- vector store

## Invariants

- a high fit score never creates a Qualified Lead (ADR-011)
- fit uses only pre-contact signals
- semantic similarity comes from the external retrieval contract, never a local vector table

## Reasons this package exists separately

- Separates pre-outreach ranking from the post-engagement qualification verdict
