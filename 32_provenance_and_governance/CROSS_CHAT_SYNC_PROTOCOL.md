---
type: protocol
status: "active-v2-in-scheduled-task; v3-designed-2026-10-28-pending-researcher-paste"
release: "Release 07"
date: "2026-10-03 (v2), 2026-10-06 (v3 written), 2026-10-13 (v3 block not applied), 2026-10-28 (v3 redesigned as a Drive bridge, claude_sync/)"
evidence: SECONDARY
sources:
  - "Project memory ways-of-working.md, 'Cross-chat continuity — standing rules' (stated 2026-10-04)"
  - "claude/CHAT_LEDGER.md; claude/CURRENT_STATE_ADDENDUM_2026-10-13.md; claude/ledger/CHAT_2026-10-13_2300Z_catchup-and-wording-fixes.md"
  - "This CLI session, 2026-10-28: direct Drive search confirming no claude/* paths exist on Drive; researcher instruction to design and hand off a claude_sync/ bridge"
related:
  - "[[32_provenance_and_governance/GOVERNANCE_RESOLUTIONS]]"
  - "[[30_failures_and_fixes/BUG_DOCUMENTATION_STATUS_DRIFT]]"
  - "[[00_project_governance/PROJECT_RULES]]"
---

# Cross-chat sync protocol

## Problem

Chats under the claude.ai Project do not share context. By 2026-10-03 several
chats had run in parallel and scheduled checks were still reporting "no model
trained" a day after B0–B5 finished.

## Standing rules (researcher, 2026-10-04)

1. **Start of any chat:** read `claude/CHAT_LEDGER.md`, the newest
   `claude/CURRENT_STATE_ADDENDUM_*.md` and `claude/SYNC_WATERMARK.md`; state
   the as-of time.
2. **End of any chat that produced a result, decision, code, file or
   correction:** write `claude/ledger/CHAT_<date>_<HHMM>Z_<slug>.md` —
   objective, artifacts and where stored, results with source, decisions and
   who made them, corrections, open items. Never edit another chat's file.
3. **Anti-hallucination:** every status claim cites a path and timestamp;
   pasted results are REPORTED until a file shows them; never say "X has not
   happened" unless every source was scanned (otherwise UNKNOWN); conflicts
   between chats are listed, not resolved.
4. **Daily scheduled check** reads only what changed after the watermark,
   groups changes by chat, flags chats with no ledger entry, and notifies the
   researcher on anything new or contradictory.

## Sources the check enumerates

S1 Project documents, S2 Project files, S3 memory, S4 git (`ls-remote` on both
repos), S5 `claude/ledger/`, S6 Drive (since v3). Not enumerable: Colab, local
`E:\Thesis`, this Obsidian vault.

## State as of 2026-10-14

- Ledger rows L-01 to L-17 (2026-09-22 to 2026-10-06), mostly inferred from
  artifacts; chat count and boundaries are ASSUMED where no ledger file exists.
- Scheduled task: daily, last run 2026-10-13T17:13Z, delta 0. Still on protocol
  v2; the v3 block (`claude/SCHEDULED_TASK_V3_PROMPT_BLOCK_2026-10-13.md`) needs
  the researcher to paste it or allow the edit.
- Flags in use: UNLOGGED, UNVERIFIED-NUMBER, DUPLICATE, STALE, CONFLICT,
  CORRUPTED-TAIL, LISTING-KEY-UNRELIABLE (Project listing `created_at` does not
  move on in-place edits).

## Relation to this vault

The ledger is the working record between vault releases. A vault release
(like this one) consolidates it into linked notes. The general method is
written up without thesis detail in the Reusable Research OS vault
(`14_implementation_validation/CROSS_SESSION_LEDGER_PRINCIPLE`).

## v3 applied — 2026-10-28 (supersedes the "S6 Drive" line above, not retracted as a plan, just finally executed)

The v3 block was written 2026-10-06 but never pasted into the Project/applied
(see the "State as of 2026-10-14" section above). During Phase 3 vault
reconciliation (2026-10-28) this CLI/vault session confirmed directly: none
of the `claude/...`-cited documents (`claude/CHAT_LEDGER.md`,
`claude/ledger/CHAT_*.md`, `claude/CURRENT_STATE_ADDENDUM_*.md`, etc.) exist
anywhere on Google Drive — searched `Thesis_Project_v12` directly, zero
hits. They live only inside the claude.ai Project's own knowledge store,
which this vault's tooling (Google Drive connector only) cannot reach at
all. This was a real, previously undiagnosed gap, not a citation error: every
`claude/...` source cited elsewhere in this vault is SECONDARY and
unreachable from this side until backfilled under the new path below.

**New concrete bridge, Drive path `Thesis_Project_v12/claude_sync/`:**

- `claude_sync/CURRENT_STATE.md` — full current-state snapshot (rewritten in
  place each sync, not diffed)
- `claude_sync/memory/` — verbatim copies of the claude.ai Project's own
  memory files (`overview.md`, `ways-of-working.md`, `areas/*.md`)
- `claude_sync/CHAT_LEDGER.md` — one row per past chat, CONFIDENT or
  RECONSTRUCTING
- `claude_sync/ledger/CHAT_<date>_<HHMM>Z_<slug>.md` — one permanent,
  never-edited-after-the-fact file per chat that changed anything
- `claude_sync/SYNC_WATERMARK.md` — last-sync UTC timestamp

Full spec (what the researcher pastes into the Desktop Project chat to
instruct it) is not duplicated here — see this session's chat transcript,
2026-10-28, "write your design for it". Rules carried over unchanged from
the v2 standing rules above (read at start, write at end, cite everything,
never silently resolve a conflict, UNKNOWN over invention).

**Status: LIVE as of 2026-10-28T07:42Z.** The researcher pasted the spec into
the Desktop Project chat, which wrote the full initial backfill:
`claude_sync/CURRENT_STATE.md`, `memory/` (6 files), `CHAT_LEDGER.md` (35
condensed rows, L-01 through L-35, plus the gap period and this backfill
chat itself), `SYNC_WATERMARK.md`, and an empty `ledger/` ready for future
entries. This CLI session read all of it the same day and ingested it into
[[32_provenance_and_governance/CLAUDE_SYNC_BACKFILL_2026-10-28]], with direct
cross-verification where this side has its own access (git tags, the N2
10fps extraction's actual current progress). See that note for the full
synthesis, including one open conflict neither side could resolve (Colab
compute budget vs. in-progress retraining prep) and a list of questions
handed back to the researcher to relay to the Desktop side.
