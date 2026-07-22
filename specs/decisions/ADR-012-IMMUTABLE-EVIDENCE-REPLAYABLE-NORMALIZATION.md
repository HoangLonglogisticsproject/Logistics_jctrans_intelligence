# ADR-012: Immutable source evidence and replayable normalization

Status: **accepted** (ARCH-0).

## Context

Normalization rules (profile parsing, dedup keys, direction classification, fit
signals) evolve. If evidence is mutated or discarded during normalization, a rule
change cannot be re-applied and provenance is lost. The audited source's
content-hash dedup and cursor patterns support an immutable-evidence model.

## Decision

`SourceEvidence` is **immutable and append-only**, keyed by `payload_hash` +
`source_identity` for idempotent acceptance. All downstream normalization
(discovery, agent/inquiry/freight derivation) is **replayable** from stored
evidence: a rule change re-derives canonical records **without re-crawling**.
Corrections are new rows, never UPDATE/DELETE of evidence.

## Alternatives considered and rejected

- **Normalize-and-discard raw evidence** — rejected: no replay, no provenance,
  re-crawl required for any rule change (and this service cannot crawl).
- **Mutate evidence in place during cleaning** — rejected: destroys the audit
  trail; conflicts with append-only doctrine (ADR-004).

## Consequences

- Storage cost for retained evidence (bounded by retention policy in
  `sourceevidence`).
- Rule iteration is cheap and safe; full traceability preserved.

## Migration impact

EVID-1 realizes immutable acceptance (R2 hashing). DISC-1 builds replayable
normalization.

## Reversal conditions

Adjust retention (not immutability) if storage pressure demands — via the
retention policy, not by mutating evidence.

## Related

`sourceevidence`, `agentdiscovery`, `freight`. Contract: SourceEvidence. Reuse:
DedupHash (R2). ADR-004.
