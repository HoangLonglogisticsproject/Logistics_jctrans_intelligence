# inquiry — Contracts

## Commands

- RecordInquiry(evidence)

## Queries

- ListInquiriesForAgent(agent_id)
- ListRecentInquiries(scope)

## Inputs

- evidence (via discovery)

## Outputs

- Inquiry record
- InquiryObserved event

## Domain events

- InquiryObserved

## External contracts

- (none — internal package)

## Versioning

Contracts follow ../../../../contracts/COMPATIBILITY_POLICY.md — additive by
default; breaking changes require a new major version and a migration window.
