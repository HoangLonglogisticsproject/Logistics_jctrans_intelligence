@AGENTS.md

# JCtrans Intelligence — Claude Code Entry Point

`AGENTS.md` is the authority; this file adds Claude-specific workflow only. Do
not duplicate the full architecture here.

## Phase

ARCH-0 is specification-only. Do not write Go, migrations, crawler, browser
adapter, outreach, or embedding code. Produce and refine specs under `specs/`.

## Before editing, report briefly

- change class (docs / spec) and the exact files in scope;
- which authority (ADR / package spec) governs the change;
- invariants preserved;
- validation to run;
- stop conditions.

Do not output a long reasoning transcript.

## Diff contract

- Smallest coherent change; every hunk maps to the task.
- Preserve unrelated formatting, names, and structure.
- Stage explicit paths only; never `git add -A`.
- Keep `.env`, secrets, logs, and scratch files out of commits.

## Navigation

- Product/business: `specs/business/`
- Architecture & package catalog: `specs/architecture/`
- Contracts: `specs/contracts/`
- Reuse audit: `specs/reuse/thg-tool-extraction/`
- Package specs: `specs/domains/jctrans-intelligence/packages/`
- Decisions: `specs/decisions/`

## Completion

Run `python scripts/build_spec_registry.py` then `python scripts/check_specs.py`
before proposing changes. Push only when requested. Never merge or enable
auto-merge unless explicitly asked.
