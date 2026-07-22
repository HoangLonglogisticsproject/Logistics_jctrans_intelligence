# agent — Responsibilities

## Purpose

Canonical JCtrans freight-forwarding company/member.

## Owns

- JCtrans member identity
- normalized profile
- membership
- verification state
- contacts
- known capabilities
- known lanes
- first-seen and last-seen facts

## Does not own

- source payload
- email state
- fit score
- qualification decision
- vector records

## Invariants

- one canonical identity per JCtrans member
- identity is stable across campaigns
- profile is derived from evidence, not authored

## Reasons this package exists separately

- Single source of truth for who an Agent is, independent of campaign or scoring
