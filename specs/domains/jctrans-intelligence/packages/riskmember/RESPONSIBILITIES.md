# riskmember — Responsibilities

## Purpose

Risk Member observations and Agent-to-risk matching decisions.

## Owns

- Risk Member observations
- normalized risk identity
- Agent-to-risk matching
- evidence
- exclusion or manual-review decision

## Does not own

- total lead qualification
- Agent identity
- fit scoring

## Invariants

- risk match is an input (exclusion/manual-review), never total qualification
- a matched agent is never silently dropped; the decision is explicit

## Reasons this package exists separately

- Keeps risk/blacklist handling separate and auditable from scoring and qualification
