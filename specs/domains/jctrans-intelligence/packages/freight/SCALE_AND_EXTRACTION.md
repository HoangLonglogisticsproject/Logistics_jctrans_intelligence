# freight — Scale and Extraction

- **Read profile:** high
- **Write profile:** low
- **Expected cardinality:** low (reference)
- **Batch needs:** no
- **Cache suitability:** yes (static)
- **Transaction boundary:** n/a
- **Failure isolation:** none
- **Deployment pressure:** all
- **Extraction threshold:** no

Extraction to an independent service requires ≥2 evidence-backed triggers
(ADR-010, ../../../../architecture/EXTRACTION_CRITERIA.md). A large folder is not
a reason.
