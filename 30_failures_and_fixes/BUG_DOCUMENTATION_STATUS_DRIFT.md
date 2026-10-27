---
type: failure
status: corrected-in-later-documents
release: "Release 07"
date: "2026-09-29 to 2026-10-13"
evidence: SECONDARY
sources:
  - "claude/CURRENT_STATE_ADDENDUM_2026-10-04_CATCHUP.md"
  - "claude/CURRENT_STATE_ADDENDUM_2026-10-06.md (H-1 to H-7, STALE lines)"
  - "claude/GOVERNANCE_RESOLUTION_2026-10-06.md"
  - "claude/LIMITATIONS_2026-10-04.md revision notes"
related:
  - "[[32_provenance_and_governance/CROSS_CHAT_SYNC_PROTOCOL]]"
  - "[[32_provenance_and_governance/GOVERNANCE_RESOLUTIONS]]"
---

# Status lines and figures that went stale across documents

Work ran in several parallel chats. Documents written by one chat were not
updated when another chat changed the facts. Known cases:

| Stale statement | Where | Corrected by |
|---|---|---|
| "Zero models trained", "no RQ1/RQ2 result", "N3 not started" | `claude/CURRENT_STATE.md`, `SESSION_LOG.md` (2026-10-01), memory `overview.md` | catch-up addendum 2026-10-04; banner 2026-10-06 (body still stale) |
| "No dataset revision pinned" | `overview.md`, first DEFENSIBILITY version | LIMITATIONS item 4 (lock written 2026-09-24) |
| "5.4M parameters" | B1 pilot note, first LIMITATIONS/DEFENSIBILITY | Drive result JSONs: 1.35–1.59M (origin of 5.4M unconfirmed; one stated guess is 1,349,967 × 4 bytes ≈ 5.4 MB) |
| "GSR offset never pixel-verified" | LIMITATIONS 2026-10-04 | narrowed after Run 2 |
| Hub tag v1.2 "never confirmed" | handout §12 | file-level comparison 2026-09-24; source text fixed 2026-10-13, `handout.pdf` not rebuilt |
| "Kept in the history of this file" | LIMITATIONS revision note | the Project store keeps no history; sentence fixed 2026-10-13 |
| "Fully verified, zero unresolved mismatches" | handout draft | narrowed 2026-10-13 |
| `RELEASE_07_STAGING_LOG.md` §9–10 "nothing recorded" | staging log | decision recorded on Drive 2026-09-29; log text never updated |
| "N2 v1.2 not yet built" | memory `areas/v12_track.md` | superseded note 2026-10-01 |

## Why it matters

A new reader (human or AI) that trusts the first document it opens gets the
wrong state. This vault's [[START_HERE]] and
[[32_provenance_and_governance/SOURCE_STORES_MAP]] exist to stop that.

## What was put in place

The cross-chat ledger and daily sync check
([[32_provenance_and_governance/CROSS_CHAT_SYNC_PROTOCOL]]).
