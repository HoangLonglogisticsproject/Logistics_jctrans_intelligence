# engagement — Contracts

## Commands

- RecordDelivery(update)
- RecordReply(update)
- ScheduleFollowup(agent)

## Queries

- GetEngagement(agent_id)
- ListFollowupsDue(scope)

## Inputs

- OutreachDeliveryUpdated (provider callback)

## Outputs

- EngagementRecorded v1

## Domain events

- EngagementRecorded

## External contracts

- `OUTREACH_PROVIDER_CONTRACT (callback)` (see ../../../../contracts/OUTREACH_PROVIDER_CONTRACT (callback).md)

## Versioning

Contracts follow ../../../../contracts/COMPATIBILITY_POLICY.md — additive by
default; breaking changes require a new major version and a migration window.
