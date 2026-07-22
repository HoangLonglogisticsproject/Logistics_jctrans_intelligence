# Package & File Rules (God-file Prevention)

Binding rules for code organization. Referenced by `AGENTS.md`. These make the
"clean-code / no-noise" discipline concrete and testable.

## Package rules

1. **One capability + one invariant per package.** If you cannot name the single
   invariant only this package protects, it is not a package.
2. **No layer folders.** No global `internal/models`, `internal/services`,
   `internal/repositories`, `internal/handlers`, `internal/managers`,
   `internal/processors`. Each package owns its model, policy, and PostgreSQL
   adapter.
3. **No dumping grounds.** No `common`, `shared`, `utils`, `helpers`, `misc`,
   `core`. A small technical helper is allowed only with a named, domain-neutral
   owner package and a proof it is neutral.
4. **A package is invalid if its purpose must be inferred from the folder name.**
5. **No catch-all `Service` type** coordinating unrelated capabilities. No
   package-level god-object.

## File rules

1. **One file, one cohesive reason to change.** Split by responsibility, not by
   line count, when a file owns multiple decisions.
2. **No repeated placeholder filenames:** `model.go`, `service.go`, `ports.go`
   (as a catch-all), `manager.go`, `processor.go`. Name files after real
   concepts/behaviour: `accept_evidence.go`, `merge_agent.go`,
   `classify_direction.go`, `assess_fit.go`, `record_reply.go`,
   `schedule_followup.go`, `qualify_agent.go`, `handover_batch.go`.
3. **No god document.** No single spec owns business meaning + schema + API +
   rollout + tests + ops simultaneously. Link separate authorities.
4. No generic DTO file holding all contracts; no repository file with queries for
   multiple business packages; no repo-wide errors/constants file.
5. Default to zero new comments; explain *why*, never *what*.

## Concrete examples

**Acceptable cohesive file** — `agent/merge_agent.go`: owns exactly the rule
"fold two candidate identities into one canonical Agent, preserving provenance".
One reason to change: the merge rule.

**Unacceptable god file** — `agent/service.go` owning create + merge + fit +
outreach lookup + qualification read. Five reasons to change; four of them belong
to other packages.

**Correct split** — separate `agent/agent.go` (entity + invariants),
`agent/membership.go` (membership state), `agent/merge_agent.go` (merge rule),
`agent/postgres.go` (adapter implementing the `agent` port). Dependency
consequence: `agentfit` imports the `agent` **port**, not its adapter, so the
merge rule can change without touching fit.

**God-doc consequence** — a package README that also holds the schema and the
event contract forces every schema change through the README's reviewers and
hides the contract from consumers who only need `CONTRACTS.md`.

## Enforcement (future)

BOOT-1 wires the R2 spec/file-size guards adapted from the audit
(`check_file_size.py`, `check_docs_governance.sh`) plus a Go-package smell check
(R1 rewrite of `check_component_structure.py`: flag >N files/pkg, vague
`utils.go`, layer-folder names). ARCH-0 records the rules; it does not run Go
checks (no Go code exists).
