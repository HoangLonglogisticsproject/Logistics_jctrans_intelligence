# qualification — Scale and Extraction

- **Read profile:** med
- **Write profile:** med
- **Expected cardinality:** med
- **Batch needs:** no
- **Cache suitability:** no
- **Transaction boundary:** per-decision
- **Failure isolation:** isolated
- **Deployment pressure:** worker
- **Extraction threshold:** no

Extraction to an independent service requires ≥2 evidence-backed triggers
(ADR-010, ../../../../architecture/EXTRACTION_CRITERIA.md). A large folder is not
a reason.
