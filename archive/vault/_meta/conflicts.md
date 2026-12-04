---
type: conflict
status: resolved
date: 2026-10-27
resolved_by: "[[../14_decisions/2026-10-27 - Recover ECC Capability Layer From Orphaned Master Branch]]"
source: chat:E--Thesis-Thesis-Project/5fa19c0c-b2e7-4d5f-9795-2492cce0d9f4.jsonl#L1148-L1255 (2026-09-14/15 session); file:.git (local branches/tags/stash, this repo)
---

**Resolved 2026-10-27:** user chose option 2 ("Recover the ECC layer"). See
[[../14_decisions/2026-10-27 - Recover ECC Capability Layer From Orphaned Master Branch]] and
[[../17_migration/MIGRATION_MANIFEST]] for what was ported and what was deliberately left out
(the stash entry). `master` branch itself is untouched — kept as history, per the never-delete rule.

# Conflict — local `master` branch vs `main` (Phase 2, batch 1)

## What exists

A local-only git branch `master` (tip `7227c5e`, never pushed to `origin`) holds real,
committed work not present on `main`/`vault-reconciliation`:

- `69ee986` — "feat: add ECC capability layer (skills, agents, hooks, memory vault)"
  (104 files, 11,637 insertions) — adds `.claude/` skills/agents/hooks and a
  `quarantine_guard.py` hook that blocks edits mentioning quarantined match 132877/132831
  outside approved exclusion context.
- `1fe4dba`, `3bd64a7` — fixes to `quarantine_guard.py`.
- `50f4ace` — "docs: add publication feasibility critique (2026-09-13)".
- `7227c5e` — "docs: bring proposal assets forward into Release 05, apply approved citation fixes".
- A stash entry (`stash@{0}`, "pending AUDIT_FIX_LOG edit + untracked release folders
  (pre release-06 branch switch)") with further uncommitted edits on top.
- Per the chat (2026-09-14/15, source above): a decision note
  `14_decisions/2026-09-15 - Local Git Vault Is Source of Truth.md` and an `AUDIT_FIX_LOG.md`
  entry were written to the working tree at the time, but the user explicitly said
  **"dont push those to git"** — so per the chat they were left as local, uncommitted edits.
  Whether they ended up in the `master` branch's history, the stash, or neither could not be
  confirmed from the chat log alone (chat ends before any further commit).

`master`'s root tree uses the *old* per-release-folder layout
(`Thesis_Research_Project_Release_0N_*/Thesis_Research_Project/...`), rooted at a fresh
"checkpoint: pre-ECC-integration" commit (`ab1de53`, 2026-09-13) — it shares **no git ancestor**
with `main`'s root (`4fcc926`, 2026-08-17): `git merge-base main master` returns nothing.

## Why this matters

`main` (what Phase 0/1 audited, what's pushed to `origin/main`, what `17_migration/MIGRATION_MANIFEST.md`
documents as the vault's official lineage through Releases 01→07) never mentions the ECC
capability layer, `quarantine_guard.py`, or `AUDIT_FIX_LOG.md` in any of its three migration
entries. The Release 07 migration note says explicitly: *"Work after 2026-09-22 existed only
outside the vault: claude.ai Project documents, Project memory notes, the results workbook, and
Drive artifacts"* — it does not mention a `master` branch at all. This reads as `master` being a
parallel exploration that was superseded/abandoned rather than merged forward, but that is an
inference, not confirmed — the vault's own history is silent on the ECC layer's fate.

## Ground truth is unsettled — needs a decision

Per the project's own rule (real data beats memory, but when two sources of equal authority —
here, two git branches — conflict and the data can't settle it, ask rather than guess): I have
not merged, ported, or deleted anything from `master`. It still exists exactly as found, plus the
one stash entry. Nothing on `main`/`vault-reconciliation` has been changed because of this finding.

## Options (none applied yet)

1. **Treat `master` as abandoned/superseded.** Record that explicitly in a new decision note on
   `main` (citing this file), and leave `master`/the stash untouched as historical record —
   satisfies "never delete."
2. **Recover the ECC layer.** Port `.claude/` (skills, agents, hooks incl. `quarantine_guard.py`)
   and `AUDIT_FIX_LOG.md` from `master` into `main`/`vault-reconciliation`, with a migration note
   explaining the gap, same as the existing Release 05/06/07 migration entries.
3. **Something else** — e.g. the ECC layer was deliberately replaced by what later became the
   `.claude/agents/` files this session just added in Phase 0, and recovering the old one would
   conflict with that.
