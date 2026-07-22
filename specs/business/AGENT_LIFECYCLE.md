# Agent Lifecycle

Business meaning of a **Logistics Agent** (a JCtrans freight-forwarding
company/member) across its life in this service. Technical contracts live in the
`agent` package spec; this doc owns business meaning only.

## What an Agent is

The canonical JCtrans member: identity, normalized profile, membership,
verification state, contacts, known capabilities, known lanes, first-seen and
last-seen facts.

## Lifecycle states (business view)

```
candidate      — extracted from SourceEvidence, not yet canonical
canonical      — validated, deduplicated, merged into one identity
in-scope       — matches the active CampaignContext scope
assessed       — has a current Agent Fit assessment
in-outreach    — an outreach sequence is active
engaged        — has recorded engagement (open/reply)
qualified      — passed qualification → becomes a Qualified Lead
excluded       — risk-member match or manual exclusion
dormant        — no activity; eligible for re-scope on a new revision
```

An Agent's identity is stable across campaigns; its **fit, engagement, and
qualification are per-campaign / per-revision** and never mutate the identity.

## What the Agent record does NOT own

Source payloads (`sourceevidence`), fit scores (`agentfit`), engagement state
(`engagement`), qualification decisions (`qualification`), vector records
(external retrieval). See `agent` package `DATA_OWNERSHIP.md`.

## Reuse note

The pure `DeriveLeadLifecycle(inputs, policy, now) → state` machine in the
audited source (`internal/models/lead_lifecycle.go`, table-tested) is the R1
template for our per-campaign state derivation — re-mapped from FB
comment/reply inputs to inquiry/outreach/reply events.
