# freight — Responsibilities

## Purpose

Pure logistics vocabulary and deterministic rules.

## Owns

- country
- port
- UN/LOCODE
- lane
- cargo type
- transport mode
- incoterm
- trade direction
- weight
- volume

## Does not own

- crawler execution
- outreach
- persistence orchestration
- vector search

## Invariants

- pure and deterministic
- no I/O, no external dependency
- no business policy (fit/qualification)

## Reasons this package exists separately

- A dependency-free shared vocabulary that every domain package can trust without coupling
