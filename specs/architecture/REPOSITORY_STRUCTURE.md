# Repository Structure

Proposed source tree for the **future** implementation. **Documented, not
created** — ARCH-0 is specification only; no `internal/` business packages exist
yet (ADR-002, modular monolith).

## Proposed tree (illustrative — do not create in ARCH-0)

```
Logistics_jctrans_intelligence/
├── AGENTS.md  CLAUDE.md  README.md
├── cmd/
│   ├── jctrans-api/        # HTTP API binary
│   ├── jctrans-worker/     # background worker binary
│   └── jctrans-migrate/    # migration runner binary
├── internal/
│   ├── campaigncontext/    # campaign_context.go directive_revision.go ...
│   ├── sourceevidence/     # evidence.go accept_evidence.go ...
│   ├── agent/              # agent.go membership.go merge_agent.go ...
│   ├── agentdiscovery/     # discover.go normalize.go dedup.go ...
│   ├── inquiry/            # inquiry.go classify_direction.go ...
│   ├── freight/            # port.go lane.go cargo.go unlocode.go ...
│   ├── riskmember/         # risk_member.go match_risk.go ...
│   ├── agentfit/           # fit_policy.go assess_fit.go ...
│   ├── outreach/           # outreach_sequence.go send_request.go ...
│   ├── engagement/         # engagement.go record_reply.go schedule_followup.go
│   ├── qualification/      # qualification_policy.go qualify_agent.go ...
│   ├── qualifiedlead/      # qualified_lead.go ...
│   ├── saleshandover/      # handover_batch.go ...
│   ├── salesoutcome/       # sales_outcome.go calibration.go ...
│   ├── source/             # companydirectory/ inquiryboard/ riskmemberlist/ worldport/
│   ├── integrations/       # controlcenter/ retrieval/ browserconnector/
│   │                       #   emailprovider/ telegram/ salescrm/
│   └── platform/           # tenantcontext/ postgres/ idempotency/
│                           #   eventdelivery/ jobruntime/ observability/
├── db/migrations/          # jctrans_intelligence schema, owned only here
├── specs/                  # THIS specification system (exists now)
└── scripts/                # spec tooling (build_spec_registry.py, check_specs.py)
```

## Rules that shape the tree

- **Business-domain-first packages** (ADR-003). No global `models/`,
  `services/`, `repositories/`, `handlers/` layer folders. No `common`,
  `shared`, `utils`, `core` dumping grounds. See `PACKAGE_RULES.md`.
- Each business package owns its PostgreSQL adapter (implements ports it owns);
  there is no shared repository package. ADR-004.
- Files are named after real concepts/behaviours, never `model.go` /
  `service.go` / `manager.go`. See `PACKAGE_RULES.md`.
- `platform/*` holds domain-neutral technical infrastructure only; every helper
  has a proven neutral owner (no helper soup).
- Composition roots live in `cmd/*`; they wire dependencies and own no policy.
