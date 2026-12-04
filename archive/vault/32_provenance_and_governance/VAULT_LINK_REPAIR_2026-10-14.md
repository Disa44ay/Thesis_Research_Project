---
type: migration-fix
status: done
release: "Release 07"
date: 2026-10-14
evidence: VERIFIED (script output this session)
approved_by: "researcher, 2026-10-14 ('Fix mechanically, log it')"
related:
  - "[[GRAPH_AUDIT]]"
  - "[[17_migration/MIGRATION_MANIFEST]]"
  - "[[17_migration/RELATED_WORK_MATRIX_FIX_PENDING]]"
---

# Obsidian link repair, 2026-10-14

## Context

The researcher opened both repositories as two separate Obsidian vaults. Before
adding Release 07 notes, a link audit using Obsidian's own resolution rules
found that the Release 06 `GRAPH_AUDIT.md` claim "all wikilinks resolve" did
not hold inside Obsidian.

## Problem found (Thesis vault, outside the nested `Release_*` snapshot folders)

59 unresolved wikilinks:

- 41 links split across a line break by the earlier text-dump rebuild (e.g.
  `[[…Candidate 02 - Tactical⏎ Spatiotemporal Retrieval]]`). Obsidian cannot
  resolve a link that spans lines.
- 11 links into the other vault (`[[../../Reusable_Research_OS/…]]`). Obsidian
  does not follow links outside a vault. The Release 06 audit assumed sibling
  checkouts.
- 5 relative links with the wrong `../` depth (three r06 diagram notes,
  `VERSION_HISTORY`).
- 9 garbled links inside `04_literature/RELATED_WORK_MATRIX.md` (known since
  Release 05).
- Both vaults' `.obsidian/app.json` contained curly quotes and was not valid
  JSON, so Obsidian ignored it. The Reusable Research OS vault had 2 wrong-depth
  links.

## Fix (mechanical, inside link brackets only)

- Line breaks inside links replaced by single spaces.
- Cross-vault links replaced by plain text: "Reusable_Research_OS vault:
  `folder/NOTE`".
- Wrong-depth relative links corrected.
- The garbled example quoted in `GRAPH_AUDIT.md` turned into inline code.
- `app.json` rewritten as valid JSON with the same two settings
  (`alwaysUpdateLinks: true`, `newLinkFormat: relative`).
- 30 Thesis files and 1 OS file changed. Written with a modification-time
  guard; none rejected.

## Left unchanged on purpose

- The 9 `RELATED_WORK_MATRIX.md` links (fixing them needs the clean source
  text; see [[17_migration/RELATED_WORK_MATRIX_FIX_PENDING]]).
- The nested `Release_01_Foundation_and_Scope_Formation/` and
  `Release_05_Executed_Feasibility_Study/` snapshot folders (history; not
  edited). They show in Obsidian's graph with their own duplicates. The
  researcher can hide them via Settings → Files and links → Excluded files.

## Result

Thesis vault 59 → 9 unresolved (the known 9). OS vault 2 → 0. Checkpoint before
the change: git `0024b96` (Thesis) and `7cf4e1c` (OS), both `v0.6.0`, with the
local working trees verified identical to them.

## Rule going forward

Wikilinks stay on one line; vault-root paths for cross-folder links; no
wikilinks across vaults. The audit script must use Obsidian semantics.
