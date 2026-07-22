# ADR-011: Pre-outreach Agent Fit separated from post-engagement Qualification

Status: **accepted** (ARCH-0).

## Context

Collapsing "score" and "lead" is the reduction the operating model forbids. A
high ranking signal (who to contact) is not a business verdict (who is a real
lead). The audited source only has a deterministic pre-contact scorer and **no
qualification/lead layer at all** ("shared battlefield, not CRM").

## Decision

**Agent Fit** (`agentfit`) is a **pre-outreach ranking** — score + tier +
recommendation + evidence + policy version — using only pre-contact signals. It
**never creates a Qualified Lead.** **Qualification** (`qualification`) is a
**post-engagement decision** (`Qualified/NeedsHumanReview/Nurturing/Disqualified`)
that may use reply state Fit cannot. Only a `Qualified` decision creates a
`QualifiedLead`. Risk-member match is an input to both, not a verdict.

## Alternatives considered and rejected

- **Single "score → lead" step** — rejected: the explicit anti-reduction; loses
  the engagement signal and floods Sales with unvetted contacts.
- **Fit auto-qualifies above a threshold** — rejected: a threshold is not
  engagement; contradicts the operating model.

## Consequences

- Two policies, two versioned decisions, two audit trails.
- Sales receives only post-engagement-qualified leads.

## Migration impact

FIT-1 and QUAL-1 are separate phases. `agentfit` is R1 (scorer); `qualification`
is greenfield (R0-build).

## Reversal conditions

None; core to the operating model.

## Related

`agentfit`, `qualification`, `qualifiedlead`. Contracts: AgentFitAssessed,
QualificationDecided, QualifiedLeadCreated. Business:
AGENT_FIT_MODEL, QUALIFICATION_MODEL.
