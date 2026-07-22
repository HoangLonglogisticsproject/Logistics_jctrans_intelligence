# THG_tool Source Baseline

The exact audited source, pinned. All reuse decisions in this folder are made
against this commit. THG_tool was **not modified** during the audit
(read-only), and no source was copied or imported.

## Pinned commit

| Field | Value |
|---|---|
| Repository | `THG_tool` |
| Remote | `https://github.com/CONG-TY-TNHH-QU-C-ANH-GLOBAL/THG_tool.git` |
| Audited commit (working tree) | `0595dada7e9011039060f5f435a31f7eedf14454` |
| Audited branch | `feat/fresh-lead-m4a-orchestrator-core` |
| `origin/main` baseline | `c362732892151ee6c1a706cf8f591a8dc9cc3c87` (Merge PR #255, fresh-lead-m3c-apply-run-result) |
| Delta HEAD vs origin/main | HEAD is **1 commit ahead** (the M4A orchestrator-core WIP) |
| Working tree at audit | **clean** (`git status --short` empty) |

## Audit scope note

- The pinned commit `0595dada` is a feature branch one commit ahead of
  `origin/main`. The one extra commit is the **Fresh-Lead M4A orchestrator
  core** — which ARCH-0 is explicitly forbidden to continue. Reuse decisions do
  **not** depend on anything unique to that commit; every reused capability
  below also exists at `origin/main` (`c362732`). Where a capability's presence
  is branch-sensitive it is flagged in `REUSE_CATALOG.csv`.
- THG_tool is a **multi-tenant Facebook Sales Intelligence** monolith. It is a
  separate product with its own remote; this service never imports it.

## What THG_tool actually is (verified)

- Go modular monolith under `internal/`, runtime store is **SQLite** (Postgres
  is a staged, incomplete cutover), plus a Chrome MV3 `local-connector-extension`
  (Facebook-only), a `specs/` V3 registry, and an `openspec/` proposal system.
- Tenant key is a single `int64 org_id`; there is **no `workspace_id`** anywhere.
- Naming traps confirmed: `internal/identity` = browser fingerprint (not tenant
  identity); `internal/workspace` = Docker-Chrome manager (not tenant workspace).

## Read-only validation performed

`git remote -v`, `git rev-parse HEAD`, `git status --short`, `git rev-list
--left-right --count origin/main...HEAD`, `git rev-parse origin/main`, and
directory/authority inspection. No write, no checkout, no fetch mutation of
THG_tool.
