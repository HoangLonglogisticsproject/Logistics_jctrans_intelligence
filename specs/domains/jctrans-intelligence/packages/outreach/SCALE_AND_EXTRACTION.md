# outreach — Scale and Extraction

- **Read profile:** med
- **Write profile:** high
- **Expected cardinality:** med
- **Batch needs:** yes (sequences)
- **Cache suitability:** no
- **Transaction boundary:** per-send
- **Failure isolation:** provider-bound
- **Deployment pressure:** worker
- **Extraction threshold:** no

Extraction to an independent service requires ≥2 evidence-backed triggers
(ADR-010, ../../../../architecture/EXTRACTION_CRITERIA.md). A large folder is not
a reason.
