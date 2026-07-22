# ADR-010: Evidence-based module extraction criteria

Status: **accepted** (ARCH-0).

## Context

Modular monoliths rot into distributed monoliths when packages are extracted for
aesthetic reasons ("it feels separate", "the folder is large"). Extraction must
be evidence-gated.

## Decision

A package may become an independent service **only** when **≥2** independent
triggers hold with evidence: independent scale profile · independent deployment
cadence · independent database ownership · distinct failure boundary · stable
external contract · dedicated team ownership · compliance/retention isolation. A
large folder alone is **never** a reason. Each extraction is its own ADR citing
the triggers, a pre-existing stable contract, and a migration + rollback plan.

## Alternatives considered and rejected

- **Extract when a package "feels" big/independent** — rejected: subjective;
  produces premature microservices.
- **Never extract** — rejected: some packages (e.g. `eventdelivery`) may earn it.

## Consequences

- The monolith stays modular; extraction stays cheap and deliberate.
- `EXTRACTION_CRITERIA.md` lists likely-first candidates (eventdelivery) and
  notes retrieval + crawler are already external (not extractions).

## Migration impact

None now; governs future structure.

## Reversal conditions

None; a meta-rule.

## Related

`EXTRACTION_CRITERIA.md`, `SCALE_MODEL.md`. ADR-002.
