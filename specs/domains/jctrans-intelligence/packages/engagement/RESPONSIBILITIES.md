# engagement — Responsibilities

## Purpose

Business communication state after outreach (delivery/open/reply/follow-up). Not an inbox.

## Owns

- delivered
- opened
- replied
- bounced
- unsubscribed
- opted out
- last contact
- follow-up due
- follow-up attempt
- stop-on-reply
- stop-on-opt-out

## Does not own

- sending (outreach owns it)
- event-delivery infrastructure
- Facebook/email inbox

## Invariants

- Reply is a business signal, not an infra inbox (ADR-008)
- opt-out/unsubscribe is terminal
- follow-ups stop on reply or opt-out

## Reasons this package exists separately

- Owns communication outcome state distinctly from sending and from delivery infrastructure
