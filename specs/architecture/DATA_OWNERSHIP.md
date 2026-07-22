# Data Ownership

Draft entity + writer-ownership catalogue. One canonical writer per durable
entity (ADR-004). Adapted from the audited `DATABASE_OWNERSHIP.md` doctrine
(one-writer-per-table, reads via projection, `org_id` on every tenant table,
append-only evidence/ledger tables).

## Ownership principles

1. **One canonical writer per durable entity.** Another package writing it is a
   violation.
2. **Reads via projection** — through the owner's read port or an approved local
   read contract; never reach into another package's rows.
3. **Tenant scoping on every durable record:** `org_id` **and** `workspace_id`.
   > Note: the audited source uses `org_id` only (no `workspace_id` anywhere).
   > `workspace_id` is a MultiPlatform Automation platform-level requirement.
   > Its availability from platform identity is an OPEN QUESTION (see below).
4. **Append-only** for `sourceevidence` and event-delivery / audit tables:
   corrections are new rows, never UPDATE/DELETE.
5. **Enforce tenancy at a choke point** (row-level security or a scoped query
   builder), not per-method `WHERE org_id=?`. The audit found the hand-threaded
   approach failed once (regression test `crawl_org_scope_test.go`); we do not
   repeat it. See `SECURITY_AND_TENANCY.md`.

## Writer-ownership matrix (draft)

| Entity | Canonical writer | Allowed readers | Tenant-scoped | Append-only |
|---|---|---|---|---|
| campaign context revision | `campaigncontext` | all business pkgs | yes | yes |
| source evidence + receipt | `sourceevidence` | `agentdiscovery` | yes | yes |
| canonical agent | `agent` | fit, outreach, qualification, discovery | yes | no |
| inquiry | `inquiry` | agentfit, qualification | yes | no |
| freight value (port/lane/cargo) | `freight` | inquiry, agentfit, discovery | no (reference data) | no |
| risk observation + match | `riskmember` | discovery, qualification | yes | evidence append-only |
| fit assessment | `agentfit` | outreach, qualification | yes | assessments append-only |
| outreach sequence + snapshot | `outreach` | engagement | yes | snapshot append-only |
| engagement event | `engagement` | qualification | yes | yes |
| qualification decision | `qualification` | qualifiedlead | yes | decisions append-only |
| qualified lead | `qualifiedlead` | saleshandover | yes | no |
| handover batch | `saleshandover` | salesoutcome | yes | batch append-only |
| sales outcome projection | `salesoutcome` | agentfit/qualification (via policy) | yes | append-only |
| event-delivery record | `platform/eventdelivery` | relay only | yes | yes |
| run/attempt correlation | `platform/jobruntime` | pipeline | yes | attempts append-only |

## Database principles (binding)

- Dedicated `jctrans_intelligence` schema/database + dedicated service role.
- Migrations owned only by this repository; **no copied THG_tool migrations**.
- No cross-service foreign keys; no cross-service direct writes; no direct reads
  of retrieval vector tables or any Platform Core writable table.
- **No server-side SQLite** in this service (unlike the audited source, whose
  runtime is SQLite — that is a THG runtime choice we do not inherit).

## Open questions

- Does platform identity supply `workspace_id`, or is `org_id` the only tenant
  key at the platform boundary today? (Owner: platform team. Blocker for
  `platform/tenantcontext` schema.) Tracked in
  `contracts/TENANT_CONTEXT.md` and the domain OPEN_QUESTIONS.
