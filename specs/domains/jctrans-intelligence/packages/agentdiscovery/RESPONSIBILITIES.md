# agentdiscovery — Responsibilities

## Purpose

Workflow that turns immutable SourceEvidence into clean, canonical Agent candidates.

## Owns

- evidence→candidate conversion
- validation
- normalization
- deduplication
- canonical merge
- campaign-scope filtering
- rejection and cleaning evidence

## Does not own

- global scheduling
- browser crawling
- fit scoring
- qualification

## Invariants

- never crawls
- never scores fit
- every rejection/merge records evidence + typed reason
- normalization is replayable from evidence

## Reasons this package exists separately

- Separates the volatile cleaning workflow from the stable Agent identity model
