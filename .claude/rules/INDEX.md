# Rules Index — Thesis_Project

This project's own governance and rule documents remain the sole authority.
Nothing below changes, overrides, or supersedes them. ECC contributed no
rule files here — see `PROPOSED_IMPROVEMENTS.md` for why.

## Native project rules (authoritative)

*(Paths below updated 2026-10-27 when this layer was recovered from the local `master` branch
onto `main`/`vault-reconciliation` — the vault was flattened out of the old
`Thesis_Research_Project_Release_05_.../Thesis_Research_Project/` per-release-folder layout
these links originally pointed to; targets are unchanged content, just moved. See
`17_migration/MIGRATION_MANIFEST.md` Release 06/07 entries for that flattening, and
`_meta/conflicts.md` for why this layer was recovered now instead of at the time.)*

- [00_project_governance/PROJECT_RULES.md](../../00_project_governance/PROJECT_RULES.md)
- [00_project_governance/CURRENT_STATE.md](../../00_project_governance/CURRENT_STATE.md)
- [14_decisions/DECISION_LOG.md](../../14_decisions/DECISION_LOG.md)
- [22_feasibility/MATCH_132831_CALIBRATION_DEFECT.md](../../22_feasibility/MATCH_132831_CALIBRATION_DEFECT.md) — match-132831 quarantine, enforced by a hook in `.claude/settings.json`
- [13_execution/ROADMAP.md](../../13_execution/ROADMAP.md) — B0–B5 model matrix

## ECC-sourced additions

None. All 8 files in ECC's `rules/common` were reviewed and excluded as either
software-engineering-specific (test coverage, SQL injection, code style —
inapplicable to a markdown research project with no source code),
Claude-Code-tool-mechanics (hooks, TodoWrite), or redundant with this
project's own, more rigorous evidence/literature protocols. See
`PROPOSED_IMPROVEMENTS.md` for the file-by-file reasoning.

## ECC capability additions (not rules, listed for cross-reference)

- `.claude/skills/` — search-first, iterative-retrieval, unified-memory,
  continuous-learning-v2, verification-loop, eval-harness, autonomous-loops
- `.claude/agents/` — planner.md, architect.md, docs-lookup.md, doc-updater.md
- `.claude/memory/project-vault.md` — spot-check against the native docs
  above before trusting; not referenced from `CURRENT_STATE.md` itself since
  that file is on the never-modify list (see `PROPOSED_CURRENT_STATE_ADDITIONS.md`
  for an optional one-line addition, queued for manual review, not applied)
