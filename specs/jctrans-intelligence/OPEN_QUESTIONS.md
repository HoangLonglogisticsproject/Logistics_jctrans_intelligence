# Open Questions

The real unresolved blockers. Resolved items are recorded so they are not
re-litigated.

| # | Question | Owner | Blocker? | Needed for | Evidence needed |
|---|---|---|---|---|---|
| RQ-1 | Does platform identity supply `workspace_id`, or only `org_id` today? (THG is org_id-only.) | Platform identity | **yes** | tenantcontext schema; retire R4 tenant adapter | TenantContext v1 contract |
| RQ-2 | Will `Automation_browser_connector` exist as a service, and on what timeline? | Platform architecture | **yes** | HAND-1 connector cutover; retire R4 crawler bridge | connector repo + contract commitment |
| RQ-3 | Is the retrieval platform deployed externally, or must this team stand it up? | Retrieval owner | no | FIT-1 | retrieval deployment decision |
| RQ-4 | JCtrans surface access — API or DOM-only (extension-scraped)? | Product / connector | no | normalization/* + SourceEvidence shape | JCtrans surface audit |
| RQ-8 | Email provider identity + callback capabilities (open/reply/bounce)? | This team | no | OUTR-1 / ENG-1 | provider selection |

## Resolved (recorded, not re-opened)

- **RQ-5 tenancy enforcement** — **RESOLVED**: typed `TenantScope` structural
  enforcement in Postgres repositories + RLS as defense-in-depth; no header
  trust; no silent workspace fallback (DATA_AND_CONTRACTS.md, ADR-0002).
- **Product input authority** — the JCtrans product requirements are now
  repository-local... — *superseded*: this consolidation folds product intent
  into SPEC.md (operating model) and PACKAGE_CATALOG.md; the prompt body is no
  longer the sole authority. If a formal JCtrans product doc is later received,
  register it and reconcile (RQ-4).
- **Reuse baseline** — **RESOLVED**: authoritative = `origin/main c362732`; M4A
  `0595dada` is experimental; feature-only paths are PROVISIONAL_NOT_MERGED and
  unused (SOURCE_BASELINE.md).
- **ApplyRunResult class** — **RESOLVED**: R1 (design) + R3 (capability), not R2
  (THG_TOOL_REUSE.md).
