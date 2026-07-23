# THG_tool Source Baseline

The pinned source for every reuse decision. THG_tool was **not modified**
(read-only), and no source was copied or imported.

## Authoritative baseline

| Field | Value |
|---|---|
| Repository | `THG_tool` (separate product: Facebook Sales Intelligence) |
| Remote | `https://github.com/CONG-TY-TNHH-QU-C-ANH-GLOBAL/THG_tool.git` |
| **Authoritative reusable-code baseline** | **`origin/main` = `c362732892151ee6c1a706cf8f591a8dc9cc3c87`** (Merge PR #255, fresh-lead-m3c-apply-run-result) |
| Experimental comparison only | `0595dada7e9011039060f5f435a31f7eedf14454` (branch `feat/fresh-lead-m4a-orchestrator-core`) — **PR-M4A is on HOLD, not an architecture authority** |
| Delta | HEAD `0595dada` is **1 commit ahead** of `origin/main` |
| Working tree at audit | clean |

**Rule:** reuse is classified against `origin/main` (`c362732`). No R1/R2
decision relies on code that exists only in the unmerged feature commit.

## Feature-only paths — PROVISIONAL_NOT_MERGED

The M4A commit adds only these (verified via `git diff --name-status c362732
0595dada`); all are R0/Facebook-specific and **nothing reuses them**:

- `cmd/scraper/crawl_campaign_orchestrator.go` (+ test), `crawl_campaign_wiring.go`
- `internal/services/facebook/crawlcampaign/orchestrator.go`, `ports.go` (+ tests)
- `internal/store/crawlrun/dispatch_info.go`, `internal/store/crawlrun/pools.go`
- (modified) `cmd/scraper/main.go`, `internal/config/config.go`, and FB-domain spec files

## Reuse basis verified in authoritative main

The crown-jewel run machinery — `internal/store/crawlrun/{apply.go,
apply_classify.go, apply_types.go, types.go}` and its tests (`apply_test.go`,
`apply_fence_test.go`, `apply_concurrency_test.go`, `claim_test.go`,
`enqueue_test.go`, `heartbeat_test.go`, `recover_test.go`) — **is present at
`c362732`** (PR #255, m3c), not feature-only. It is therefore a legitimate reuse
basis, but is classified **R1 (design/invariant) + R3 (external capability)**,
never R2 (see THG_TOOL_REUSE.md): it is a stateful durable PostgreSQL
transaction, not reusable pure code.

## What THG_tool is (verified)

Multi-tenant Facebook Sales Intelligence Go monolith; runtime store is SQLite
(Postgres cutover staged/incomplete); Chrome MV3 `local-connector-extension`
(Facebook-only); tenant key is a single `int64 org_id` with **no
`workspace_id`**. Naming traps: `internal/identity` = browser fingerprint (not
tenancy); `internal/workspace` = Docker-Chrome manager (not tenancy).
