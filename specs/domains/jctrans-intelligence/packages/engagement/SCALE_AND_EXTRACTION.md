# engagement — Scale and Extraction

- **Read profile:** high
- **Write profile:** high
- **Expected cardinality:** high
- **Batch needs:** yes (timers)
- **Cache suitability:** no
- **Transaction boundary:** per-event
- **Failure isolation:** provider-bound
- **Deployment pressure:** worker
- **Extraction threshold:** no

Extraction to an independent service requires ≥2 evidence-backed triggers
(ADR-010, ../../../../architecture/EXTRACTION_CRITERIA.md). A large folder is not
a reason.
