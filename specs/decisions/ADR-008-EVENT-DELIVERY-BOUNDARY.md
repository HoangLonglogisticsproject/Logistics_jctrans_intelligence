# ADR-008: eventdelivery is infrastructure, not an email/message inbox

Status: **accepted** (ARCH-0).

## Context

"Outbox" and "Inbox/Consumer receipt" are transactional patterns. Naming a
top-level package `outbox` or `inbox` conflates infrastructure with business
capability — and `inbox` collides with the business concept of an Agent's Reply.
The audited outbox is a types-only FB-named scaffold with no relay.

## Decision

Provide a single infrastructure package **`platform/eventdelivery`** covering
transactional event records, pending delivery, delivery attempts, retries,
consumer receipts, deduplication, and dead-letter state. There is **no**
top-level `outbox` or `inbox` package. The business concept of **Reply belongs
to `engagement`**, not to event delivery. `eventdelivery` has no responsibility
for Facebook inbox, email inboxes, agent replies, outreach messages, or
engagement tracking.

## Alternatives considered and rejected

- **Top-level `outbox` + `inbox` packages** — rejected: patterns masquerading as
  capabilities; `inbox` collides with business Reply.
- **A business `notifications` package** — rejected: delivery is infra
  (`eventdelivery`); channel is an integration (`integrations/telegram`).

## Consequences

- One clear owner for cross-plane delivery; business Reply stays in `engagement`.
- Adopts the audited `Envelope`/`Status` **shape** (R3) but rewrites the FB
  `EventType` list and builds the absent relay + receipts (R1).

## Migration impact

HAND-1 realizes the relay. BOOT-1 adopts the envelope shape into contracts.

## Reversal conditions

None; naming/ownership constraint.

## Related

`platform/eventdelivery`, `engagement`. Contracts: all `*_EVENTS.md`. Reuse:
outbox shape (R3), relay (R1).
