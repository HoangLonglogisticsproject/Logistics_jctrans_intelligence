# salesoutcome — Scale and Extraction

- **Read profile:** low
- **Write profile:** low
- **Expected cardinality:** low
- **Batch needs:** no
- **Cache suitability:** no
- **Transaction boundary:** per-outcome
- **Failure isolation:** tolerant of absence
- **Deployment pressure:** worker
- **Extraction threshold:** no

Extraction to an independent service requires ≥2 evidence-backed triggers
(ADR-010, ../../../../architecture/EXTRACTION_CRITERIA.md). A large folder is not
a reason.
