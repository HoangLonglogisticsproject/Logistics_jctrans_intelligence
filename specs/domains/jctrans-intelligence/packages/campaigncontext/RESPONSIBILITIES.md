# campaigncontext — Responsibilities

## Purpose

Local immutable projection of the exact Campaign + DirectiveRevision needed to process JCtrans intelligence.

## Owns

- external campaign reference (campaign_id)
- directive reference + revision
- normalized intent snapshot
- selected countries/lanes/cargo/surfaces
- fit-policy reference
- qualification-policy reference
- rubric versions
- campaign-note snapshot
- correlation with crawl runs

## Does not own

- raw prompt
- prompt compiler
- mutable campaign lifecycle
- global scheduler
- dispatch
- browser accounts
- user/RBAC

## Invariants

- context is immutable once stored
- pinned to exactly one DirectiveRevision
- never becomes the mutable Campaign source of truth

## Reasons this package exists separately

- Isolates the service from the mutable Campaign source of truth
- Provides the correlation spine for every downstream record
