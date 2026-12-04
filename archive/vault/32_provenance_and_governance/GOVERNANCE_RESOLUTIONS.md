---
type: record
status: active
release: "Release 07"
date: "2026-09-28 to 2026-10-13"
evidence: SECONDARY
sources:
  - "claude/GOVERNANCE_CONFLICT_RESOLUTION_2026-09-28.md (updated 09-29, 09-30)"
  - "claude/GOVERNANCE_RESOLUTION_2026-10-06.md"
  - "claude/ledger/CHAT_2026-10-13_2300Z_catchup-and-wording-fixes.md"
related:
  - "[[32_provenance_and_governance/CROSS_CHAT_SYNC_PROTOCOL]]"
  - "[[30_failures_and_fixes/BUG_DOCUMENTATION_STATUS_DRIFT]]"
---

# Governance resolutions

## 2026-09-28 check (items from the automated state check)

| Item | Outcome |
|---|---|
| Clock offset / window count 8,897 vs 8,890 | not a conflict: v1.0 superseded by the deliberate v1.2 track; Release 06 contains neither number (checked by cloning the release-06 tag) |
| Duplicate pre-N3 checklist files | same document at two times of day; provenance notes added; `_v2` authoritative |
| `V12_TRACK_README.md` saved 7 times, 5 versions unrecoverable | closed as unresolvable; the two readable copies agree word for word |
| Held-match decision | decided 2026-09-29, Option B ([[14_decisions/2026-09-29 - Held Matches Option B]]) |
| Proposal PDF duplicate | the blank-fields proposal is canonical; the other copy was already archived during Release 05; no move needed. An earlier paraphrase of where the files sat was wrong, and a local session correctly refused to act on it |
| Release 06 on GitHub vs mapping report | matches; no drift; Release 07 not yet packaged |

## 2026-10-06 resolution (first session with direct Drive access)

| Flag | Outcome |
|---|---|
| H-1 handout §12 says Hub tag match "never confirmed" | stale text; fixed in source 2026-10-13 |
| H-2/H-3 workbook has 3 Wilcoxon rows and no B5 data | the workbook is the partial party; Drive holds all 10 tests and B5 for all folds |
| H-4 workbook wording too strong | follow LIMITATIONS wording; workbook text not yet rewritten |
| H-5 "kept in the history of this file" | false (no history kept); fixed 2026-10-13 |
| H-6 handout progress checked against later versions | provenance gap, cannot be closed |
| H-7 "fully verified" | narrowed 2026-10-13 |
| Stale CURRENT_STATE / SESSION_LOG lines | banner added; body still stale |

## 2026-10-14 (this release)

Primary files read again directly from Drive; per-fold B0 and B5 values and all
10 tests now in the vault. Relation-density correlations reproduced and a new
caveat added (density barely varies). Obsidian link defects repaired
([[32_provenance_and_governance/VAULT_LINK_REPAIR_2026-10-14]]).
