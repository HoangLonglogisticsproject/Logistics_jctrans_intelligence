# Engagement and Follow-up

Business meaning of communication state after an outreach is sent. Owned by
`engagement`. **This package is not called `inbox`** (ADR-008): Reply is a
business concept here, not an infrastructure inbox.

## State it owns

delivered; opened; replied; bounced; unsubscribed; opted out; last contact;
follow-up due; follow-up attempt; stop-on-reply; stop-on-opt-out.

## Rules

- Engagement **observes** the outcome of outreach sends and provider callbacks;
  it does not send (that is `outreach`).
- Follow-ups are due based on time + engagement state and are **stopped** by
  reply or opt-out. Opt-out and unsubscribe are terminal and suppress all future
  outreach.
- A **Reply is a business signal** consumed by `qualification`. The
  transactional event-delivery infrastructure (`platform/eventdelivery`) never
  owns Reply — see ADR-008. Do not conflate the two.

## Reuse note

The audited source models "engagement" as FB comment submitted → verified +
`ThreadStatus` from FB DM threads — the **verification semantics are R0** (FB
DOM), but the **delivery → verify → reply ledger model** is an R1 shape. The
pure lifecycle-derivation pattern (`DeriveLeadLifecycle`) applies here too (R1)
for computing `follow-up due` from timestamps.
