# salesoutcome — Responsibilities

## Purpose

Local projection of Sales/Booking outcomes; calibration feedback.

## Owns

- Sales acceptance
- rejection/lost reason
- conversion
- Booking reference
- outcome time
- feedback for qualification calibration

## Does not own

- the canonical Booking record
- the Sales CRM record

## Invariants

- a projection, never the canonical Booking/CRM record
- tolerates late or missing outcomes
- calibration feeds fit/qualification via policy, never direct import

## Reasons this package exists separately

- Closes the loop with a local, calibration-focused projection without owning the CRM
