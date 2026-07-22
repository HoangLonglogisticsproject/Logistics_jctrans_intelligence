# Compatibility Policy

How contracts evolve without breaking producers or consumers.

## Versioning

- Each contract is versioned (`v1`, `v2`, …). The version is explicit in the
  payload/envelope.
- **Additive, backward-compatible** changes (new optional field, new enum value
  with a defined default) stay within the same major version.
- **Breaking** changes (remove/rename a field, change a type, tighten a
  constraint) require a new major version; producer and consumer negotiate a
  migration window where both versions are accepted.

## Transport neutrality

- Contracts are defined as **semantic shapes**, not wire formats. Binding to
  HTTP / NATS / Kafka / gRPC is deferred until a phase actually requires it.
- No contract in ARCH-0 names a transport. The event envelope shape (from the
  audited outbox) is transport-agnostic.

## Consumer robustness

- Consumers ignore unknown fields (forward-compatible).
- Consumers treat a missing optional field as its documented default.
- Duplicate deliveries are idempotent no-ops (idempotency key + receipt).

## Rejection

- A payload missing a required field or failing tenant identity is **rejected**,
  not partially processed. Rejections are logged with `trace_id` and the reason
  code; they are not silently dropped.
- Wrong-tenant payloads collapse to a stale/rejected outcome (adopted from the
  audited `ApplyRunResult` tenant-probe defense).

## Ordering

- Contracts state their ordering assumption explicitly. Default: **no global
  ordering**; correctness comes from idempotency + monotonic version/cursor
  fields, not delivery order (the audited `GREATEST` cursor pattern).
