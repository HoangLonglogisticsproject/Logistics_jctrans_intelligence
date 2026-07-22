# Scale Model

Per-package scale profile. The service is a modular monolith; a package becomes
an independent service only under the evidence bar in `EXTRACTION_CRITERIA.md` —
a large folder is never a reason.

## Deployment units

`jctrans-api` (request-bound), `jctrans-worker` (volume-bound), `jctrans-migrate`
(job). See `DEPLOYMENT_TOPOLOGY.md`.

## Per-package profile (draft)

| Package | Read | Write | Cardinality | Batch | Cache | Txn boundary | Failure isolation |
|---|---|---|---|---|---|---|---|
| campaigncontext | high | low | low (revisions) | no | yes (immutable) | single revision insert | low blast radius |
| sourceevidence | low | high | very high | yes (bulk accept) | no | per-evidence accept | append-only, isolated |
| agent | high | med | high | yes (dedupe/merge) | yes (identity) | per-agent merge txn | medium |
| agentdiscovery | high | med | high | yes | no | per-batch | medium |
| inquiry | med | high | high | yes | no | per-inquiry | low |
| freight | high | low | low (reference) | no | yes (static) | n/a | none |
| riskmember | med | low | med | yes | yes | per-match | low |
| agentfit | high | med | high | yes (rank batches) | partial | per-assessment | isolated (recompute) |
| outreach | med | high | med | yes (sequences) | no | per-send | provider-bound |
| engagement | high | high | high | yes (timers) | no | per-event | provider-bound |
| qualification | med | med | med | no | no | per-decision | isolated |
| qualifiedlead | med | low | med | no | no | per-lead | low |
| saleshandover | low | low | low (batches) | yes | no | per-batch | CRM-bound |
| salesoutcome | low | low | low | no | no | per-outcome | tolerant of absence |
| platform/eventdelivery | high | high | very high | yes (relay) | no | outbox txn | DLQ isolates |
| platform/jobruntime | high | high | high | no | no | fenced attempt | fence isolates |

## Hotspots

- `sourceevidence` + `engagement` + `platform/eventdelivery` are the
  write-heaviest; they are append-only and horizontally shardable by tenant.
- `agentfit` is compute-heavy but recomputable — no durable coupling, safe to
  scale workers.
