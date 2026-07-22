# Failure Model

How the service fails safely. Grounded in the audited fence/apply/idempotency
machinery (R2) which is designed for exactly-once-effect under retries.

## Principles

- **Idempotent effects, not idempotent calls.** Evidence acceptance, event
  delivery, and run-result application are keyed so a retry re-produces the same
  committed state (the audit's `ApplyRunResult` classifies replays:
  `Applied` / `AlreadyApplied` / `StaleRejected` / `ConflictingReplay`).
- **Fenced writes.** Run/attempt writes match `{org_id, run_id, attempt,
  status}`; a stale worker's write hits zero rows instead of clobbering a newer
  attempt (`platform/jobruntime`, R2 from `crawlrun`).
- **Durable-first, then notify.** State is committed to Postgres before any
  event/notification; the transactional outbox relays after commit
  (`platform/eventdelivery`, ADR-008).
- **Human-required is a terminal state, not a retry.** Checkpoints / ambiguous
  qualification route to human review and never auto-clear (adopted from the
  audited account-safety model).

## Failure boundaries per stage

| Stage | Failure | Handling |
|---|---|---|
| evidence intake | duplicate evidence | idempotent accept → receipt returns `AlreadyAccepted` |
| discovery | ambiguous merge | record cleaning evidence; route to review, do not guess |
| fit | retrieval unavailable | degrade to non-semantic fit (audit's fallback ladder pattern); mark evidence |
| outreach | provider send error | retryable via outbox; bounded retries, no retry storms |
| engagement | provider callback lost | reconciliation from provider; follow-up timers are idempotent |
| qualification | policy conflict | `NeedsHumanReview` |
| handover | CRM unavailable | outbox retry; batch stays pending until acknowledged |
| outcome | late/never | projection tolerates absence; calibration uses what arrives |

## Retry / backoff

- Exponential backoff with cancellation (R2 `runtime/retry.go` `WithRetry[T]`).
- **No retry storms, no risk-triggered rotation** (platform invariant).
- Dead-letter after bounded attempts; DLQ is inspected, not auto-replayed.

## Restart

- Workers are stateless; all durable state is in Postgres. On restart, in-flight
  runs are recovered by fence + heartbeat timeout (R2 `crawlrun` recover path).
