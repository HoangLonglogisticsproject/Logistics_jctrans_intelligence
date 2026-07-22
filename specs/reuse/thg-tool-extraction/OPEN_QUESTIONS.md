# Reuse Open Questions

Unresolved decisions blocking specific reuse realizations. Each has an owner and
a blocker status. ARCH-0 records them; it does not resolve them.

| # | Question | Owner | Blocks | Status | Evidence needed |
|---|---|---|---|---|---|
| RQ-1 | Does platform identity provide `workspace_id`, or is `org_id` the only tenant key today? | Platform team | `platform/tenantcontext` schema; R4 tenant bridge exit | **open, blocker** | platform identity contract / TenantContext v1 |
| RQ-2 | Will `Automation_browser_connector` exist as a separate service, and on what timeline? | Platform architecture | CONN-1; R4 crawler bridge exit | **open, blocker** | connector repo + contract commitment |
| RQ-3 | Is the retrieval service deployed as an external service, or must this team stand it up? | Retrieval owner | FIT-1; `RETRIEVAL_CONTRACT` | **open** | retrieval deployment decision |
| RQ-4 | Does the JCtrans source expose an API, or only DOM (extension-scraped)? | Product / connector | `source/*` adapters; SOURCE_EVIDENCE shape | **open** | JCtrans surface audit (no product spec was supplied on disk) |
| RQ-5 | Which tenancy choke point — Postgres RLS or scoped query builder? | This team (BOOT-1) | `platform/postgres`; SECURITY_AND_TENANCY | **open** | prototype both; measure |
| RQ-6 | Is a local operator-auth needed, or is all auth service-to-service via platform? | This team | whether `auth` R2 is realized at all | **open** | platform auth model |
| RQ-7 | Real-Postgres CI availability (the source gates real-PG tests on a DSN)? | This team (BOOT-1) | `platform/*` integration parity tests | **open** | CI Postgres service |
| RQ-8 | Email provider identity + capabilities (which provider, callbacks for open/reply)? | This team (OUTR-1) | `OUTREACH_PROVIDER_CONTRACT`; engagement callbacks | **open** | provider selection |

## Note on missing input

No JCtrans technical specification or product roadmap was found on disk in either
repository; the ARCH-0 prompt body is treated as the authoritative product input
(recorded in the domain `OPEN_QUESTIONS.md`). RQ-4 depends on obtaining the real
JCtrans surface details.
