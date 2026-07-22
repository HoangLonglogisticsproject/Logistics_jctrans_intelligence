# agentdiscovery — Scale and Extraction

- **Read profile:** high
- **Write profile:** med
- **Expected cardinality:** high
- **Batch needs:** yes
- **Cache suitability:** no
- **Transaction boundary:** per-batch
- **Failure isolation:** medium
- **Deployment pressure:** worker
- **Extraction threshold:** no

Extraction to an independent service requires ≥2 evidence-backed triggers
(ADR-010, ../../../../architecture/EXTRACTION_CRITERIA.md). A large folder is not
a reason.
