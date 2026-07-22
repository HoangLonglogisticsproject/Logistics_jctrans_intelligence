# campaigncontext — Contracts

## Commands

- ProjectCampaignContext(revision)

## Queries

- GetContextForRun(crawl_run_id)
- GetActiveContext(campaign_id)

## Inputs

- CampaignContext v1
- DirectiveExecutionRequest v1

## Outputs

- stored immutable context revision

## Domain events

- (consumes) DirectiveExecutionRequest

## External contracts

- `CAMPAIGN_CONTEXT` (see ../../../../contracts/CAMPAIGN_CONTEXT.md)
- `DIRECTIVE_EXECUTION_REQUEST` (see ../../../../contracts/DIRECTIVE_EXECUTION_REQUEST.md)

## Versioning

Contracts follow ../../../../contracts/COMPATIBILITY_POLICY.md — additive by
default; breaking changes require a new major version and a migration window.
