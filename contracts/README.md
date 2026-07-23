# Contracts

Cross-service semantic contracts for `logistics.jctrans.intelligence`. **ARCH-0
specifies them; they are not implemented yet.**

The authoritative contract catalog — every contract's producer/consumer,
idempotency key, correlation fields, PII, versioning, and rejection behaviour —
lives as a table in
[../specs/jctrans-intelligence/DATA_AND_CONTRACTS.md](../specs/jctrans-intelligence/DATA_AND_CONTRACTS.md).
It is deliberately one table, not one Markdown file per contract.

When implementation begins, this directory holds the **versioned schema
definitions** (e.g. JSON Schema / protobuf / Go types) for those contracts —
one schema per contract, transport-neutral, generated or hand-written. No
schema is added in ARCH-0.

## Rules

- Contracts are transport-neutral; binding to HTTP/NATS/Kafka is deferred until a
  phase needs it.
- Additive changes stay within a major version; breaking changes require a new
  major version and a producer/consumer migration window.
- Every contract carries the correlation set (`org_id`, `workspace_id`,
  `campaign_id`, `directive_revision`, `crawl_run_id`, `rubric_version` where
  applicable) + `trace_id`, and (for events/commands) an idempotency key.
- No contract contains a Facebook model.
