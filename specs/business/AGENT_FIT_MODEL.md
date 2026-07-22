# Agent Fit Model

Business meaning of the **pre-outreach ranking** decision. Owned by `agentfit`.
Separated from post-engagement Qualification by ADR-011.

## Purpose

Decide **who to contact** and in what priority, before any outreach is sent.
Fit is a ranking, not a verdict.

## Inputs it may consider

country, lane, cargo, membership, inquiry recency, semantic similarity (via the
external retrieval contract), contact availability, risk status, and the
campaign-specific fit policy / rubric.

## Output

- fit score;
- tier (Hot / Warm / Cold, or another approved tier set);
- recommended-for-outreach decision;
- evidence (which signals drove the score);
- policy / rubric version.

## Hard rule

**A high Agent Fit score must not automatically create a Qualified Lead.** Fit
ranks; qualification (post-engagement) decides. Fit may recommend outreach; it
may never short-circuit engagement or qualification.

## Reuse note

The deterministic scorer from the audited source
(`internal/scoring/scorer.go`: `Weights` + `Thresholds` + org-supplied
`Guidance`, explicitly vertical-neutral, tested) is the R1 weights model / R2
math. FB engagement signals (reactions, comments) are replaced by freight
signals (lane match, volume, cargo type, inquiry recency). Semantic similarity
comes from the **external** retrieval service (ADR-007), never a local vector
table.
