---
type: audit
status: current
date: 2026-10-27
source: scratchpad script `audit_links.py` (static scan of all .md files under the live vault, excluding `.git`, `.obsidian`, `_meta`, `.claude`, and the two frozen `Release_01`/`Release_05` archive-copy folders)
---

# Vault Audit — 2026-10-27 (Phase 1)

Scanned 246 Markdown files in the live vault tree.

## 1. Wikilink integrity

**9 pre-existing broken wikilinks**, all in `04_literature/RELATED_WORK_MATRIX.md` (e.g.
`[[04_literature/sources/SOURCE -   BAA ... FAANTRA 2025]]`, line-wrapped and whitespace-padded
by an earlier table-conversion pass). Verified: the target files DO exist under
`04_literature/sources/` (e.g. `SOURCE - FAANTRA 2025.md`) — only the link text is garbled.

**Not a new finding.** This exact issue was already identified and deliberately left unfixed in a
prior release's audit — see `GRAPH_AUDIT.md` lines ~38-50: *"Per the no-invention rule, the 9
pre-existing RELATED_WORK_MATRIX.md links were left unmodified rather than silently reformatted,
since correcting a table's structure risks changing its evidentiary content."* This pass confirms
the same 9 links, in the same state, and makes the same call: **left unchanged**. If this is ever
fixed, it should be a dedicated, reviewed edit to just the bracket text (not a table reflow), done
in its own commit — not bundled into an unrelated batch.

No other broken wikilinks found anywhere else in the live vault (0/237 other files).

## 2. Duplicate note stems

One pair shares a filename: `CURRENT_STATE.md` (root) and `00_project_governance/CURRENT_STATE.md`.
**Not a defect.** The `00_project_governance` copy is the intentionally-preserved Release 05
snapshot; its own body (`## Release 06 note`, `## Release 07 note`) already documents that it is
superseded by the root file and tells readers to use root `CURRENT_STATE.md` as current. This is
the project's existing "keep history, add a superseded-by pointer" convention working correctly.
No action taken.

## 3. Frontmatter coverage

124 of 246 files (~50%) have no YAML frontmatter — concentrated in notes from early releases
(00_context through roughly Release 04/05-era files across `01_goals_constraints`, `04_literature`,
`05_direction`, `06_research_gaps`, `07_topic_selection`, early `14_decisions` entries, etc.).
Later notes (most of `14_decisions` from 2026-09 onward, `19_verification`, `25_–32_` folders)
consistently use the `type/status/date/related` frontmatter schema.

This reads as an intentional migration boundary, not drift: the vault's own convention (stated in
multiple Release-06/07 notes, e.g. `00_project_governance/CURRENT_STATE.md`'s "Release 06 note")
is to keep older snapshots exactly as they stood rather than rewrite them in place. Retrofitting
frontmatter onto 124 legacy files would require inventing `created` dates for files that don't
state one — that violates the no-invention rule unless each date is pulled from a real source
(e.g. `git log --follow` first-commit date per file). **Not done in this pass.** If wanted later,
this is a well-scoped Phase 3 batch: one fetcher reads each file's real git history for its date,
one decider proposes the frontmatter add, one QA checks the date against `git log`, per the normal
loop — not a bulk find/replace.

## 4. Orphan notes (no incoming wikilink)

21 files have no other note linking to them. Sampled all 21: they are glossary/concept stubs
(`05_direction/concepts/SoccerNet.md`, `Ball Action Anticipation.md`, etc.), standalone source
notes, pre-Release-06 archive/README files, and Mermaid diagram files under `docs/diagrams/` (which
are referenced by embed/transclusion or external tooling, not `[[wikilinks]]`). None looked like
accidentally-stranded content. No action taken; listed here for visibility.

## 5. Already fixed this session (Phase 0, prior commit)

An accidental nested git repository was staged as a gitlink when committing pending edits
(`Release_01_Foundation_and_Scope_Formation/Thesis_Research_Project/` has its own `.git/`, was
previously untracked, and a broad `git add -A` picked it up as mode `160000`). Removed from the
index and added to `.gitignore`; the archival copy itself is untouched on disk. See commit
`e071107` on `vault-reconciliation`.

## Net result

No vault content required changes in this audit pass. The vault's existing provenance/history
conventions (supersede notes, deliberately-frozen snapshots, documented prior audit decisions)
were already being followed correctly; this pass re-verified that rather than finding new defects.
