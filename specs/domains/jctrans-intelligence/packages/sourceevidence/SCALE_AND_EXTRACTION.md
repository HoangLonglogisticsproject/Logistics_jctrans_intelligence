# sourceevidence — Scale and Extraction

- **Read profile:** low
- **Write profile:** high
- **Expected cardinality:** very high
- **Batch needs:** yes (bulk accept)
- **Cache suitability:** no
- **Transaction boundary:** per-evidence accept
- **Failure isolation:** append-only isolated
- **Deployment pressure:** worker
- **Extraction threshold:** candidate if intake spikes decouple

Extraction to an independent service requires ≥2 evidence-backed triggers
(ADR-010, ../../../../architecture/EXTRACTION_CRITERIA.md). A large folder is not
a reason.
