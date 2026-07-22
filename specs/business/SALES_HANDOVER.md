# Sales Handover

Business meaning of handing Qualified Leads to Oversea Sales. Owned by
`saleshandover`.

## What it owns

handover batch; selected Qualified Leads; campaign-note snapshot; export
snapshot; handover actor and time; acknowledgement state; handover events.

## Rules

- Handover selects `Qualified` leads (from `qualifiedlead`) into an immutable
  **batch** with a snapshot of the campaign note and exported fields.
- Handover **does not own the Sales CRM source of truth**. It emits a
  `SalesHandoverRequested` event / export and tracks acknowledgement; the CRM
  owns the canonical record (`integrations/salescrm`,
  `specs/contracts/SALES_HANDOVER_EVENTS.md`).
- Acknowledgement (`SalesHandoverAcknowledged`) closes the handover loop and
  unblocks outcome tracking.

## Reuse note

No handover/export layer exists in the audited source — **greenfield
(R0-build)**. The Control-Center projection direction and event-delivery
mechanics (transactional outbox → consumer receipt) are the R3 contract basis
(`platform/eventdelivery`, ADR-008).
