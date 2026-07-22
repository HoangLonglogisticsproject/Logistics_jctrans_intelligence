# Extraction Plan

How reused concepts become code in this repo — **all future work**, not ARCH-0.
ARCH-0 classifies; realization happens in the implementation phases
(`specs/decisions/` roadmap / domain roadmap).

## Method by class

- **R0** — no action; JCtrans equivalents are greenfield in their owning phase.
- **R1** — reimplement the concept in the target package during that package's
  phase; cite the source concept in the PR; write new tests.
- **R2** — re-author the pure code in the target package (rename, cut deps per
  `DEPENDENCY_CUT.md`), port or rewrite the source's tests, prove parity per
  `PARITY_TEST_PLAN.md`. **No copy/paste; no import.**
- **R3** — define the contract in `specs/contracts/`, implement a client in
  `integrations/*`, consume the external service.
- **R4** — build the temporary anti-corruption adapter with owner + rollback +
  exit condition; track its removal.

## Sequenced realization (maps to roadmap phases)

| Phase | Reused items realized |
|---|---|
| BOOT-1 | spec tooling (R2, done in ARCH-0); `platform/postgres` dialect + migrator (R2); event envelope shape (R3); observability taxonomy (R1) |
| DOM-1 | `freight` (new); `DeriveLeadLifecycle` concept (R1) for agent/inquiry states |
| EVID-1 | `sourceevidence` accept + `DedupHash`/idempotency (R2); `platform/idempotency` |
| DISC-1 | `leadDedupKey` (R2), `filter.Evaluate` (R2), ingest ordering (R1) |
| RISK-1 | riskmember (greenfield) |
| FIT-1 | `scoring/scorer` weights (R1) + retrieval contract (R3) |
| OUTR-1 | hexagonal ports (R1) + `OUTREACH_PROVIDER_CONTRACT` (R3) |
| ENG-1 | lifecycle machine (R1) for engagement/follow-up |
| QUAL-1 | qualification (greenfield) + human-override idiom (R1) |
| LEAD-1 | qualifiedlead (greenfield) |
| HAND-1 | saleshandover (greenfield) + `platform/eventdelivery` relay (R1) + Control-Center projection |
| OUTC-1 | salesoutcome (greenfield) + calibration feedback |
| CONN-1 | connector contracts (R3); retire the legacy crawler R4 adapter |
| (cross) | `platform/jobruntime` fence + ApplyRunResult (R2) underpins EVID-1..CONN-1 |

Each realization PR must reference the corresponding `REUSE_CATALOG.csv` row and
mark its `status` (classified → in-progress → realized).
