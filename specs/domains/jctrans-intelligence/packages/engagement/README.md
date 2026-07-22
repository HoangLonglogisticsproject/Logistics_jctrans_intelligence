# Package: engagement

**Business meaning:** Business communication state after outreach (delivery/open/reply/follow-up). Not an inbox.

**Lifecycle state:** proposed (approved for spec; not implemented — ARCH-0).

## Entry point

This is the authoritative spec folder for the `engagement` package. Authorities:

- [RESPONSIBILITIES.md](RESPONSIBILITIES.md) — purpose, owns/does-not-own, invariants
- [CONTRACTS.md](CONTRACTS.md) — commands, queries, events, external contracts
- [DATA_OWNERSHIP.md](DATA_OWNERSHIP.md) — canonical data, writer, retention, PII
- [CODE_STRUCTURE.md](CODE_STRUCTURE.md) — proposed source paths + filenames
- [DEPENDENCY_RULES.md](DEPENDENCY_RULES.md) — allowed/forbidden imports
- [TEST_STRATEGY.md](TEST_STRATEGY.md) — test plan
- [SCALE_AND_EXTRACTION.md](SCALE_AND_EXTRACTION.md) — scale profile + extraction bar
- [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md) — unresolved decisions

## Links to platform authorities

- Package rules: [../../../../architecture/PACKAGE_RULES.md](../../../../architecture/PACKAGE_RULES.md)
- Dependency map: [../../../../architecture/DEPENDENCY_MAP.md](../../../../architecture/DEPENDENCY_MAP.md)
- Reuse class: **R1 ledger/lifecycle model** — see [../../../../reuse/thg-tool-extraction/REUSE_CATALOG.csv](../../../../reuse/thg-tool-extraction/REUSE_CATALOG.csv)
