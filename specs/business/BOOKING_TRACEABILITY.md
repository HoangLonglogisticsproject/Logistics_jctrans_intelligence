# Booking Traceability

Business meaning of closing the loop with Sales/Booking outcomes. Owned by
`salesoutcome`.

## What it owns (local projection only)

Sales acceptance; rejection / lost reason; conversion; Booking reference;
outcome time; feedback for qualification calibration.

## Rules

- `salesoutcome` holds a **local projection** of outcomes reported by Sales —
  it does **not** own the canonical Booking or CRM record.
- Outcomes feed back to **calibrate** `agentfit` and `qualification` policies,
  closing the loop `CEO intent → … → outcome → better fit/qualification`.
- Traceability chain preserved end to end: every outcome traces to its
  `QualifiedLead → SalesHandover → Qualification → Engagement → Outreach →
  AgentFit → Agent → SourceEvidence → CrawlRun → CampaignContext →
  DirectiveRevision → Campaign`.

## Correlation

The correlation identifiers established at `campaigncontext`
(`campaign_id`, `directive_revision`, `crawl_run_id`, `rubric_version`) are
carried through every stage so a Booking can be attributed back to the exact
campaign revision and rubric that produced the lead. See
`specs/architecture/DATA_FLOW.md`.
