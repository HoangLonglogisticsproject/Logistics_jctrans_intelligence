# Package Catalog

Authoritative catalog of approved packages, and the record of rejected/merged
proposals. Full per-package detail lives in
`specs/domains/jctrans-intelligence/packages/<name>/`. Reuse classes are grounded
in the THG_tool audit (`specs/reuse/thg-tool-extraction/`).

A package is approved only if it owns a distinct capability + invariant, owns or
references specific data, and a developer cannot mistake its purpose. A package
listed in the ARCH-0 prompt is **not** auto-approved.

## Approved business packages (14)

| Package | Owns (canonical data) | Reads (not owned) | Key invariant | Reuse class |
|---|---|---|---|---|
| `campaigncontext` | immutable context revisions, correlation set | Campaign/Directive ids (external) | immutable, revision-pinned | R1 (new; no DirectiveRevision in source) + R3 Control-Center contract |
| `sourceevidence` | immutable evidence + acceptance receipt | correlation ids | evidence immutable, idempotent accept | R2 hashing (`dbutil.DedupHash`) + R1 accept flow |
| `agent` | canonical member identity, profile, lanes | evidence refs | one identity per member | R1 (`lead_lifecycle` derive) |
| `agentdiscovery` | candidate→canonical workflow, cleaning evidence | evidence, campaign scope | never crawls, never scores | R1 ingest ordering + R2 `leadDedupKey` |
| `inquiry` | freight demand signals | agent + evidence refs | signal, never auto-lead | R1 |
| `freight` | ports, lanes, cargo, UN/LOCODE, direction | — (pure) | deterministic, dependency-free | R1 (new deterministic domain) |
| `riskmember` | risk observations, match evidence, exclusion decision | agent refs | risk match = input, not verdict | R1 |
| `agentfit` | fit assessments (score/tier/evidence/policy ver) | agent, inquiry, risk, retrieval | high fit ≠ qualified | R1 `scoring/scorer` weights + R2 math |
| `outreach` | sequence state, message snapshot, provider ref | agent contacts, templates | never embeds a provider | R1 `leadoutreach/ports` template (engine greenfield) |
| `engagement` | delivery/open/reply/follow-up state | outreach refs | Reply is business state (not `inbox`) | R1 ledger model |
| `qualification` | decisions + evidence + policy ver | agent, fit, engagement, risk | post-engagement decision | R0-build (absent in source) + R1 override idiom |
| `qualifiedlead` | qualified-lead lifecycle | qualification refs | created only by Qualified decision | R0-build |
| `saleshandover` | handover batch, snapshot, ack state | qualified leads | not CRM source of truth | R0-build + R3 event contract |
| `salesoutcome` | local outcome projection + calibration feedback | handover refs | not canonical Booking | R0-build + R3 event contract |

## Approved platform packages (6) — technical infrastructure

Catalogued here; **no per-package spec folder** (they are neutral infra, not
business domains). Each has a proven neutral owner (no helper soup).

| Package | Capability | Reuse class |
|---|---|---|
| `platform/tenantcontext` | `org_id` + `workspace_id` scoping primitive; entitlement check | R3 platform contract (note: source is org_id-only; workspace_id is new) |
| `platform/postgres` | pool, dialect shim, migration runner | R2 (`dbutil/dialect*`, `migrator` runner — tested) |
| `platform/idempotency` | idempotency keys, payload hashing, consumer receipts | R2 (`dbutil.DedupHash`) + R1 receipts (absent in source) |
| `platform/eventdelivery` | transactional event records, delivery, retry, dedup, DLQ | R3 Envelope/Status shape + R1 relay (source is types-only scaffold) |
| `platform/jobruntime` | durable run/attempt/fence, retry/backoff, bounded worker, shutdown | R2 (`crawlrun` fence + `ApplyRunResult` + `runtime/retry` — tested) |
| `platform/observability` | structured logging/tracing fields, health projection | R1 (`runtime/events` taxonomy pattern; rename all metrics) |

## Approved source adapters (4)

`source/companydirectory`, `source/inquiryboard`, `source/riskmemberlist`,
`source/worldport`. External-platform translation boundaries; emit evidence,
never create leads or own canonical persistence. Reuse class **R0/R1** (JCtrans
DOM/API is greenfield; the adapter-contract seam pattern from the connector is
R2, but lives in the shared connector, not here).

## Approved integrations (6)

`integrations/controlcenter`, `integrations/retrieval`,
`integrations/browserconnector`, `integrations/emailprovider`,
`integrations/telegram`, `integrations/salescrm`. Own **no** business invariant;
implement ports owned by business/platform packages. Reuse class **R3** (stable
contracts) / **R4** (temporary THG adapter, ADR-009).

## Rejected / merged proposals

| Proposal | Decision | Reason |
|---|---|---|
| `platform/telemetry` + `platform/health` | **Merged** → `platform/observability` | Neither owns durable data or an independent invariant; health is an output of observability. Splitting is speculative. |
| `matching` | **Rejected** (fold into `agentfit` + `riskmember`) | "Matching" is not a capability; it is what fit (agent↔campaign) and riskmember (agent↔risk) already do. A `matching` package would be a name without an invariant. |
| `leadgeneration` | **Rejected** | Umbrella name for the whole pipeline; owns nothing. Every stage already has an owner. |
| `forwarderdiscovery` | **Rejected** (= `agentdiscovery`) | Synonym; "forwarder" duplicates the `Agent` term. Use the ubiquitous term. |
| `inquiryintelligence` | **Rejected** (fold into `inquiry` + `agentfit`) | Vague; "intelligence" is not a capability. Signals live in `inquiry`; ranking in `agentfit`. |
| `notifications` | **Rejected** (= `integrations/telegram` + `platform/eventdelivery`) | Delivery is infra (`eventdelivery`); channel is an integration. A business `notifications` package owns no invariant. |
| `outbox` | **Rejected** (= internal detail of `platform/eventdelivery`) | Transactional outbox is a pattern, not a top-level capability (ADR-008). |
| `inbox` | **Rejected** (= `engagement` for Reply; nothing else) | Business Reply belongs to `engagement`; there is no infra inbox in this service. |
| `common` / `shared` / `utils` / `helpers` / `core` | **Rejected** | Dumping grounds; forbidden by `PACKAGE_RULES.md`. Every helper gets a named neutral owner. |
| global `models` / `services` / `repositories` / `handlers` | **Rejected** | Layer folders; forbidden by ADR-003. Each package owns its own model + adapter. |
