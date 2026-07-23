@AGENTS.md

# JCtrans Intelligence — Claude Code Entry Point

`AGENTS.md` is the authority; this adds Claude workflow only.

## Phase

ARCH-0 is specification only. Do not write Go, migrations, crawler, browser
adapter, outreach delivery, embeddings, or UI. Edit specs under
`specs/jctrans-intelligence/`, `docs/adr/`, `contracts/`.

## Before editing, report briefly

Change class (docs) + exact files in scope; the governing authority (ADR / spec
section); invariants preserved; stop conditions. No long reasoning transcript.

## Diff contract

Smallest coherent change; every hunk maps to the task; preserve unrelated
formatting/names. Stage explicit paths only; never `git add -A`. Keep `.env`,
secrets, logs, and scratch files out of commits.

## Navigation

Entry point `specs/jctrans-intelligence/SPEC.md`; decisions `docs/adr/`;
contracts catalog in `specs/jctrans-intelligence/DATA_AND_CONTRACTS.md`.

## Completion

Push only when requested. Never merge or enable auto-merge unless explicitly
asked.
