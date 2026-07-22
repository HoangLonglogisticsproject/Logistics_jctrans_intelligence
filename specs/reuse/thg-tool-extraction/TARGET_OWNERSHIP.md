# Target Ownership

Where each reused concept lands in this service's architecture, and who owns it.

| Reused concept (class) | Target package | Target service |
|---|---|---|
| Fenced run lifecycle + ApplyRunResult (R2) | `platform/jobruntime` | logistics.jctrans.intelligence |
| Generic retry/backoff (R2) | `platform/jobruntime` | logistics.jctrans.intelligence |
| SQL dialect / pool (R2) | `platform/postgres` | logistics.jctrans.intelligence |
| Migration runner (R2) | `platform/postgres` | logistics.jctrans.intelligence |
| Payload hashing / idempotency key (R2) | `platform/idempotency` | logistics.jctrans.intelligence |
| Consumer receipts / dedup (R1; absent in source) | `platform/idempotency` | logistics.jctrans.intelligence |
| Event envelope/status + relay (R3 shape / R1 relay) | `platform/eventdelivery` | logistics.jctrans.intelligence |
| Structured event taxonomy (R1) | `platform/observability` | logistics.jctrans.intelligence |
| SSE log stream (R2) | `platform/observability` | logistics.jctrans.intelligence |
| JWT/bcrypt/AES + roles (R2/R1) | `platform/tenantcontext` | logistics.jctrans.intelligence |
| Lead dedup identity (R2) | `agentdiscovery` | logistics.jctrans.intelligence |
| Content filter (R2) | `agentdiscovery` | logistics.jctrans.intelligence |
| Ingest ordering (R1) | `agentdiscovery` | logistics.jctrans.intelligence |
| Lifecycle state machine (R1) | `qualifiedlead` / `engagement` / `qualification` | logistics.jctrans.intelligence |
| Deterministic scorer (R1) | `agentfit` | logistics.jctrans.intelligence |
| Hexagonal ports template (R1) | `outreach` | logistics.jctrans.intelligence |
| Human-override idiom (R1) | `qualification` | logistics.jctrans.intelligence |
| Retrieval engine (R3) | `integrations/retrieval` → external | automation.retrieval |
| Connector contract + adapter registry (R3) | `integrations/browserconnector` → external | automation.browser.connector |
| Account-safety model (R1) | (shared connector) | automation.browser.connector |
| Spec registry tooling (R2) | `scripts/` | logistics.jctrans.intelligence |
| Legacy crawler bridge (R4) | `integrations/browserconnector` (ACL) | transition only |
| org_id→TenantContext bridge (R4) | `platform/tenantcontext` (ACL) | transition only |

## Ownership rules

- Every R2/R1 item has a **single owner package** in the target — none are
  orphaned into a `shared`/`common` bucket.
- Items owned by `automation.retrieval` / `automation.browser.connector` are
  **not** in this repo — they are consumed via contract (R3) or bridged
  temporarily (R4). This service never hosts crawler or vector code.
- No target package exists solely to hold a reused item; each is a package that
  earns its place in `PACKAGE_CATALOG.md` on business/technical grounds.
