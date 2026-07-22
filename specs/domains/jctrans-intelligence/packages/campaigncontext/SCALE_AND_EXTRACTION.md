# campaigncontext — Scale and Extraction

- **Read profile:** high
- **Write profile:** low
- **Expected cardinality:** low (revisions)
- **Batch needs:** no
- **Cache suitability:** yes (immutable)
- **Transaction boundary:** single revision insert
- **Failure isolation:** low blast radius
- **Deployment pressure:** api+worker
- **Extraction threshold:** never (correlation spine)

Extraction to an independent service requires ≥2 evidence-backed triggers
(ADR-010, ../../../../architecture/EXTRACTION_CRITERIA.md). A large folder is not
a reason.
