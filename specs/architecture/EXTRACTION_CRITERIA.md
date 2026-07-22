# Extraction Criteria

When (and only when) a package may leave the modular monolith to become an
independent service. ADR-010. Prevents premature microservices.

## The bar

A package may be extracted only when **at least two** independent triggers hold
with evidence:

1. **Independent scale profile** — its read/write curve diverges materially from
   the rest (e.g. `sourceevidence` intake spikes decoupled from the pipeline).
2. **Independent deployment cadence** — it releases on a different rhythm than
   the monolith.
3. **Independent database ownership** — it already owns a cleanly separable
   schema with no cross-package joins.
4. **Distinct failure boundary** — its failures should not and do not couple to
   the rest.
5. **Stable external contract** — its interface has been versioned and stable
   across releases.
6. **Dedicated team ownership.**
7. **Compliance / retention isolation** — it has data-handling obligations the
   rest does not.

## Explicit non-reasons

- "The folder is large." Split files, not services.
- "It feels separate." Conceptual separation is what packages model.
- "It might scale someday." Speculative; YAGNI.

## Likely first candidates (if evidence appears)

- `platform/eventdelivery` + relay → a shared delivery service (triggers 1,4,5).
- The retrieval boundary is **already external** (ADR-007) — not an extraction,
  a pre-existing service.
- The crawler is **already external** (ADR-006) — never in this monolith.

## Process

Extraction is an ADR of its own, citing the two+ triggers with evidence, a
stable contract already in `specs/contracts/`, and a migration + rollback plan.
No extraction happens implicitly.
