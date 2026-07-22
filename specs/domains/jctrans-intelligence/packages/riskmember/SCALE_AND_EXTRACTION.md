# riskmember — Scale and Extraction

- **Read profile:** med
- **Write profile:** low
- **Expected cardinality:** med
- **Batch needs:** yes
- **Cache suitability:** yes
- **Transaction boundary:** per-match
- **Failure isolation:** low
- **Deployment pressure:** worker
- **Extraction threshold:** no

Extraction to an independent service requires ≥2 evidence-backed triggers
(ADR-010, ../../../../architecture/EXTRACTION_CRITERIA.md). A large folder is not
a reason.
