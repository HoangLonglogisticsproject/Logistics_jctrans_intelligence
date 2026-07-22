# agent — Scale and Extraction

- **Read profile:** high
- **Write profile:** med
- **Expected cardinality:** high
- **Batch needs:** yes (merge)
- **Cache suitability:** yes (identity)
- **Transaction boundary:** per-agent merge
- **Failure isolation:** medium
- **Deployment pressure:** api+worker
- **Extraction threshold:** no

Extraction to an independent service requires ≥2 evidence-backed triggers
(ADR-010, ../../../../architecture/EXTRACTION_CRITERIA.md). A large folder is not
a reason.
