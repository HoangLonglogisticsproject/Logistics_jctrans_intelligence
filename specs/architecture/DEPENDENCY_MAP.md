# Dependency Map

Exact package dependency direction. Acyclic by construction: strict layering,
with backward "feedback" expressed as **events/policy versions**, never imports.

## Layers (imports point downward only)

```
L7  saleshandover → salesoutcome
L6  qualification → qualifiedlead
L5  outreach → engagement
L4  agentfit
L3  agent · inquiry · riskmember        (canonicalization)
L2  agentdiscovery
L1  sourceevidence
L0  source/* adapters                    (evidence intake)
────────────────────────────────────────────────────────
X   campaigncontext        (read by L1..L7 for scope/correlation)
P   platform/*             (tenantcontext, postgres, idempotency,
                            eventdelivery, jobruntime, observability)
I   integrations/*         (edges; implement ports owned by business pkgs)
D   freight                (pure; imported by inquiry, agentfit, agentdiscovery)
```

## Conceptual flow vs allowed imports

The operating-model sequence (source → evidence → discovery → agent/inquiry/
freight/risk → fit → outreach → engagement → qualification → lead → handover →
outcome) is the **conceptual** flow. It does **not** mean each package imports
the next. Forward progression across a boundary uses:

- **commands** (a caller invokes a package's command port), or
- **domain events** via `platform/eventdelivery` (e.g.
  `SourceEvidenceAccepted` → discovery reacts), or
- an **orchestrator** in `cmd/*` wiring, when a direct import would couple.

Backward references (e.g. `salesoutcome` calibrating `agentfit`) are **always**
events + policy versions — `salesoutcome` never imports `agentfit`, and
`agentfit` reads a calibrated policy version, not outcome rows.

## Required prohibitions (ADR-003, ADR-004)

- Business packages must not import HTTP handlers, vendor SDKs, browser-extension
  types, or pgvector.
- `freight` must not import `outreach` or `qualification` (or anything above L3).
- `agent` must not import email providers.
- `qualification` must not directly write Sales CRM tables.
- `source/*` adapters must not create Qualified Leads.
- `integrations/*` must not own business invariants.
- PostgreSQL adapters implement ports owned by their business package; no shared
  repository package.
- No package queries another package's tables directly without an approved local
  read contract (projection).
- **No package imports THG_tool source** (ADR-009).

## Cycle prevention

- Imports flow strictly down layers; equal-layer packages
  (`agent`/`inquiry`/`riskmember`) do not import each other — they share only
  `freight` (L-D) and communicate via events.
- `campaigncontext` and `platform/*` are imported by many but import no business
  package (they sit outside the layer stack).
- A future BOOT-1 import-boundary check (R1 rewrite of the audit's
  `check_import_boundaries.sh`) enforces this in CI.
