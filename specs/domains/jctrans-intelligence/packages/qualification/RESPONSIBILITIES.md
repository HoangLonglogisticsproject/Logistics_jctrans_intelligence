# qualification — Responsibilities

## Purpose

Post-engagement business decision (Qualified/NeedsHumanReview/Nurturing/Disqualified).

## Owns

- qualification decision
- evidence
- policy version
- human review/override record

## Does not own

- Qualified Lead lifecycle (qualifiedlead owns it)
- Sales CRM tables
- fit scoring

## Invariants

- qualification is post-engagement
- only a Qualified decision creates a QualifiedLead (ADR-011)
- must not directly write Sales CRM tables

## Reasons this package exists separately

- Owns the business verdict distinctly from pre-outreach fit and from lead lifecycle
