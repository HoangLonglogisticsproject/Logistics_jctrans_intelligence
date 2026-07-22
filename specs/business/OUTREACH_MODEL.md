# Outreach Model

Business meaning of contacting a selected Agent. Owned by `outreach`.

## What outreach owns

approved template reference + version; country/campaign-specific message
snapshot; recipient selection; send request; sequence state; provider message
reference; send status.

## Rules

- Outreach uses **approved, versioned** templates. The message actually sent is
  snapshotted (immutable audit of what went out).
- Outreach **does not implement an email provider**. It calls the email-provider
  integration through a contract (`integrations/emailprovider`,
  `specs/contracts/OUTREACH_PROVIDER_CONTRACT.md`).
- Outbound is **approval-gated** unless an explicit campaign policy enables
  execution (platform invariant, inherited from the audited doctrine).
- Sequencing (initial + follow-ups) is owned here; **delivery/open/reply state
  is owned by `engagement`** — outreach requests, engagement observes.

## Reuse note

There is **no email sequence engine** in the audited source — outreach there is
Facebook comment/DM actions gated by an action ledger, and the mailer is
invite-only SMTP. So the email-sequence engine is **greenfield (R0-build)**. The
reusable asset is the **hexagonal ports template**
(`internal/services/facebook/leadoutreach/ports.go`: three narrow,
consumer-owned, store-free interfaces with adapters in the composition root) —
R1 pattern for the outreach↔provider seam. The delivery→verify→reply **ledger
model** (`store/coordination/action_ledger.go`) is an R1 shape for engagement.
