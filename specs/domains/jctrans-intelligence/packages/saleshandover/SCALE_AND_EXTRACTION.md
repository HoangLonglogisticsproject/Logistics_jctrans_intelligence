# saleshandover — Scale and Extraction

- **Read profile:** low
- **Write profile:** low
- **Expected cardinality:** low (batches)
- **Batch needs:** yes
- **Cache suitability:** no
- **Transaction boundary:** per-batch
- **Failure isolation:** CRM-bound
- **Deployment pressure:** api+worker
- **Extraction threshold:** no

Extraction to an independent service requires ≥2 evidence-backed triggers
(ADR-010, ../../../../architecture/EXTRACTION_CRITERIA.md). A large folder is not
a reason.
