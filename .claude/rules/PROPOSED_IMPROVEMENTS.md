# Proposed Improvements — Thesis_Project

Nothing here is accepted. Each entry is a candidate for the user to accept
or reject manually; none has been merged into any native project file.

## Outcome: no proposals

All 8 files in ECC's `rules/common/` were read in full and evaluated against
this project. None qualified as a genuine, non-redundant, applicable addition:

| File | Reason excluded |
|------|------------------|
| `coding-style.md` | Source-code conventions (immutability, function-length limits, naming) — this project has no source code. |
| `testing.md` | Unit/integration/E2E test coverage requirements — not applicable to a markdown research project. |
| `code-review.md` | PR/commit code-review checklist (SQL injection, XSS, test coverage) — not applicable. |
| `security.md` | Secrets, SQL injection, XSS, CSRF, auth — not applicable to this project's content. |
| `patterns.md` | Repository pattern, API response envelopes — software architecture patterns, not applicable. |
| `performance.md` | Model-selection strategy and context-window advice is Claude-Code-usage guidance, not a project rule; the build-troubleshooting section doesn't apply (no builds). |
| `hooks.md` | Pure Claude Code tool mechanics (hook types, TodoWrite) — belongs in tool configuration, not project rules. |
| `git-workflow.md` | Assumes a feature-branch/PR model; this project's actual convention (forward-fix commits only, full-snapshot releases, no amend/rebase) is more specific and already documented in `10_change_log/VERSIONING_AND_GIT.md`-equivalent and this project's release history — ECC's generic conventional-commits format isn't a clear improvement. |
| `development-workflow.md` | Step 0 ("verify prior art before building new") is a genuinely general principle, but this project already enforces a stricter, domain-specific version of it via its literature/evidence pipeline (`04_literature/`, `19_verification/PHASE_1_RELATED_WORK_LOCK.md`) — proposing ECC's code-search-oriented version here would be a downgrade, not an addition. |
| `agents.md` | The agent roster table is ECC-specific; the "Delegation Completion Contract" (a spawned subtask must be collected, not orphaned) is a genuine general principle, but it governs how Claude/agents behave during a session, not project research conduct — it doesn't fit this document's scope as a *project* rule. |

If the user disagrees with any exclusion above, the source is
`rules/common/` in github.com/affaan-m/ECC (main branch) — not copied into
this repo, since nothing survived review.
