---
type: protocol
status: active-v2-in-scheduled-task
release: "Release 07"
date: "2026-10-03 (v2), 2026-10-06 (v3 written), 2026-10-13 (v3 block not applied)"
evidence: SECONDARY
sources:
  - "Project memory ways-of-working.md, 'Cross-chat continuity — standing rules' (stated 2026-10-04)"
  - "claude/CHAT_LEDGER.md; claude/CURRENT_STATE_ADDENDUM_2026-10-13.md; claude/ledger/CHAT_2026-10-13_2300Z_catchup-and-wording-fixes.md"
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
