# RunFence v1

The fencing primitive that makes run processing safe under retries and stale
workers. Direct R2 reuse of the audited `crawlrun` `Fence{OrgID,RunID,Attempt}`
(rename only), realized in `platform/jobruntime`.

| Dimension | Value |
|---|---|
| Semantic owner | `platform/jobruntime` (this service) |
| Producer | shared connector / control plane (issues run+attempt) |
| Consumer | every package that writes run-correlated state |
| Version | v1 |
| Tenant identity | `org_id`, `workspace_id` |
| Correlation | `crawl_run_id`, `attempt` |
| Idempotency key | `(org_id, crawl_run_id, attempt)` |
| Ordering | monotonic attempt; monotonic cursor (`GREATEST`) |
| Retry | new attempt row; one retry per parent enforced by unique index |
| Compatibility | additive |
| Rejection | write whose fence ≠ current running attempt → **zero rows affected** (stale-rejected), never clobbers a newer attempt |
| PII | none |
| Retention | append-only attempts |
| Observability | attempt state transitions, fence rejections counted |

Semantics (from `ApplyRunResult`): a terminal apply is classified as
`Applied` / `AlreadyApplied` (deterministic replay) / `StaleRejected` (fence
mismatch or wrong tenant) / `ConflictingReplay` (terminal with different
values → mutates nothing). This is the correctness backbone of the pipeline
(`FAILURE_MODEL.md`).
