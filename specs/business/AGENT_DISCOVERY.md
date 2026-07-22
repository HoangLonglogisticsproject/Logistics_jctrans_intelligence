# Agent Discovery

Business meaning of turning raw JCtrans evidence into clean, canonical Logistics
Agents. Owned by the `agentdiscovery` package.

## The workflow

```
SourceEvidence (immutable)
  → validate            (well-formed, in-scope surface, adapter version known)
  → normalize           (profile fields, contacts, capabilities, lanes)
  → deduplicate         (match against existing canonical Agents)
  → merge               (fold into one canonical identity, keep provenance)
  → scope-filter        (retain only Agents matching the CampaignContext)
  → record cleaning     (rejections and merges keep evidence + reason)
```

## Rules

- Discovery **consumes** immutable `SourceEvidence`; it never crawls.
- Discovery **produces** candidate → canonical `Agent` records; it never scores
  fit or qualifies.
- Every rejection and every merge records evidence and a typed reason (auditable,
  replayable). Normalization is **replayable** from evidence (ADR-012).
- Discovery does not own global scheduling or browser crawling.

## Reuse note

The ingest **ordering** from the audited source
(`internal/leadingest/ingest.go`: validate → deterministic-score → gate →
persist → cursor) is the R1 shape. The pure URL-first `leadDedupKey`
(`internal/store/leads/dedup_key.go`, tested) is an R2 dedup-identity basis,
re-keyed from FB permalinks to JCtrans member identity + evidence URLs.
FB URL canonicalization (`internal/fburl`) is **R0** — not reused.
