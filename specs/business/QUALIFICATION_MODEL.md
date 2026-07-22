# Qualification Model

Business meaning of the **post-engagement** business decision. Owned by
`qualification`. Separated from pre-outreach Agent Fit by ADR-011.

## Purpose

Decide **who is a real lead** after engagement has produced signal (a reply, a
quote request, sustained interest).

## Inputs it may use

Agent profile; Agent Fit evidence; Inquiry signals; engagement/reply state;
Risk Member decision; company qualification policy; human review / override.

## Output

- decision: `Qualified` / `NeedsHumanReview` / `Nurturing` / `Disqualified`;
- evidence (what drove the decision);
- policy version.

## Rules

- Qualification is **post-engagement** — it may use reply state that Fit cannot.
- A `Qualified` decision is what creates a `Qualified Lead` (`qualifiedlead`) —
  a high Fit score never does (ADR-011).
- `NeedsHumanReview` routes to a human; the decision and override are recorded.
- Risk-member match is an **input** (exclusion / manual-review), not the whole
  decision.

## Reuse note

The approval / human-review / qualified-lead layer **does not exist** in the
audited source (it is deliberately "shared battlefield, not CRM"). Qualification
is therefore **greenfield (R0-build)**. The reusable idiom is the "explicit user
pick bypasses the veto, records why" governance pattern
(`internal/leadingest/force_lead.go`, tested) — R1 for human override.
