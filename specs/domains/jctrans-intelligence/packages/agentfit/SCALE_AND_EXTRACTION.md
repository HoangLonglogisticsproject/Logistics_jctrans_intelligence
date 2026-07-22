# agentfit — Scale and Extraction

- **Read profile:** high
- **Write profile:** med
- **Expected cardinality:** high
- **Batch needs:** yes (rank batches)
- **Cache suitability:** partial
- **Transaction boundary:** per-assessment
- **Failure isolation:** isolated (recomputable)
- **Deployment pressure:** worker
- **Extraction threshold:** no

Extraction to an independent service requires ≥2 evidence-backed triggers
(ADR-010, ../../../../architecture/EXTRACTION_CRITERIA.md). A large folder is not
a reason.
