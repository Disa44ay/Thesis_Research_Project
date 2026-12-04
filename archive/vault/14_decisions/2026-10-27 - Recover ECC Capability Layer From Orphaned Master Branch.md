---
type: decision
status: decided
date: 2026-10-27
related:
  - "[[../_meta/conflicts]]"
  - "[[../17_migration/MIGRATION_MANIFEST]]"
---

# Decision: Recover ECC Capability Layer From Orphaned `master` Branch

## Context

Phase 2 chat-batch processing (vault reconciliation, source `chat:E--Thesis-Thesis-Project/
5fa19c0c-...#L1148-1255`) found a local-only git branch `master` holding real committed work
— a `.claude/` skills/agents/hooks layer, `AUDIT_FIX_LOG.md` — that was never merged into `main`
and is absent from all three of `main`'s own migration-manifest entries (Release 05/06/07). Full
detail: `_meta/conflicts.md`.

## Options considered

1. Mark `master` abandoned; leave it untouched as history, add only a pointer note.
2. Recover the `.claude/` layer and `AUDIT_FIX_LOG.md` onto `main`/`vault-reconciliation`.
3. Recover everything including the one pending stash entry on top of `master`.

## Choice

Option 2. The stash (option 3) was excluded — it diffs against the old per-release-folder paths
and duplicates/renames files already superseded by the current flat layout, so applying it would
reintroduce stale structure rather than recover anything missing.

## Decided by

User, explicitly ("Recover it"), in response to this session surfacing the conflict.

## Consequences

- `.claude/agents/`, `.claude/hooks/` (`quarantine_guard.py`, `linkedin_guard.py`),
  `.claude/memory/project-vault.md`, `.claude/rules/*`, `.claude/settings.json`,
  `.claude/skills/*`, and root `AUDIT_FIX_LOG.md` now exist on `main`/`vault-reconciliation`.
  Full inventory and the link-path fixes applied: `17_migration/MIGRATION_MANIFEST.md`
  ("ECC Capability Layer Recovery (2026-10-27)" section).
- `.claude/settings.json`'s `PreToolUse`/`PostToolUse` hooks (quarantine guard, LinkedIn guard,
  continuous-learning-v2 observe hooks) are now live for future Edit/Write/MultiEdit calls in
  this project, not just at the time they were written.
- The `master` branch and its one stash entry are left exactly as they were — nothing deleted.
- `project-vault.md` and `AUDIT_FIX_LOG.md` are recovered as frozen historical documents, not
  updated to current facts; both now carry an explicit staleness notice rather than being
  rewritten.

## See also

`_meta/conflicts.md`, `17_migration/MIGRATION_MANIFEST.md`.
