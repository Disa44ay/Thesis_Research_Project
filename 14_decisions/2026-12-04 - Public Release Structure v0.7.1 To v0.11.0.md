---
type: decision
status: decided
date: "2026-12-04"
decided_by: "researcher (approved the plan and the push), main agent (release boundaries and wording)"
evidence: VERIFIED
sources:
  - "git history of Thesis_Project (branch vault-reconciliation) and the tags on github.com/Disa44ay/Thesis_Research_Project"
  - "[[KNOWLEDGE_GRAPH]] Release 08 to Release 11 spines"
related:
  - "[[RELEASE_HISTORY]]"
  - "[[18_version_history/VERSION_HISTORY]]"
---

# Decision: public release structure for v0.7.1 to v0.11.0

## Decision

- Each public version is one release commit on `main`. Its files are the vault state at that point plus release notes for it and every earlier release.
- The original small commits of each period stay attached as the second parent of the release commit, with unchanged dates and hashes.
- `v0.7.0` is not moved. Its problems are corrected forward in `v0.7.1`.
- Release notes for 08 to 11 were written on 2026-12-04, after the work they describe. They are not backdated.
- `.claude/` tooling, empty `Untitled.*` files and `.zip` packages are not tracked. The nested `Release_05_Executed_Feasibility_Study/` copy is kept because some notes mention it.
- `CURRENT_STATE.md` is carried as it was and was not rewritten for any release.
- A later `v1.0.0` will present the research in a reader-friendly repository form. It is planned separately.
- `Reusable_Research_OS` still has no `v0.7.0` tag and was not touched.

## Why

The researcher wants anyone cloning one version to see the full history and working process up to that version.
