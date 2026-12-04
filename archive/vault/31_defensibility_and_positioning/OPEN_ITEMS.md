---
type: register
status: current
release: "Release 07"
updated: 2026-10-14
sources:
  - "claude/CURRENT_STATE_ADDENDUM_2026-10-13.md, 10-06; claude/GOVERNANCE_RESOLUTION_2026-10-06.md; claude/ledger/CHAT_2026-10-13_2300Z_catchup-and-wording-fixes.md; claude/SESSION_HANDOFF_QA_2026-09-30.md"
related:
  - "[[31_defensibility_and_positioning/LIMITATIONS_REGISTER]]"
  - "[[31_defensibility_and_positioning/FUTURE_WORK_PUBLICATION_TRACK]]"
  - "[[CURRENT_STATE]]"
---

# Open items (as of 2026-10-14)

## Research (affect what can be claimed)

1. GSR zero offset: a paired per-sample test, or more halves. Highest leverage.
2. Seed variance: a few repeated B3 (or B1–B3) runs per fold; confirm whether
   the two existing B3 runs used identical settings.
3. Independent replication of N1 on the locked snapshot by a second person or
   account.
4. 132877 H1 +12-frame residual: unexplained.
5. Literature-note proposals awaiting a decision (not approved as of this
   date): test-time ablation on saved checkpoints with bootstrap CIs;
   leave-one-match-out for B1–B3 with three pre-declared comparisons (min p
   0.0039); a 132877 sensitivity row; error by time-to-event; one stronger
   frozen backbone.

## Thesis write-up

6. Related-work sentence distinguishing anticipation from spotting (Ochin,
   FOOTPASS) — still owed.
7. FOOTPASS re-added to the proposal's related-work (approved earlier, editable
   source).
8. Objective 5 (end-to-end demo, one variant, no recurring paid
   infrastructure): no evidence it was built. **Unknown.**
9. Thesis deadline: roughly late Oct–Nov 2026 (stated 2026-09-29); the
   10-day build window stated on 2026-09-30 has passed.

## Records and housekeeping

10. Re-export the results workbook from Drive JSONs (all 10 tests, B5 epochs,
    B0 per-fold, corrected text).
11. Rebuild `handout.pdf` (source text fixed 2026-10-13; images not in Project).
12. `claude/CURRENT_STATE.md` body still stale under its 2026-10-06 banner.
13. `RELEASE_07_STAGING_LOG.md` §2 (8-match numbers) and §9–10 (decision not
    recorded) stale.
14. Scheduled sync task still on protocol v2; the v3 block was written but not
    applied (permission check blocked the edit).
15. `common_v12.load_manifest()` broken against gdown 5.2.2; module not
    patched.
16. `n2_v12.py` and `bas_class_census()` have no standalone code review.
17. Drive housekeeping candidates (outdated `.bak` files, aborted run folder,
    duplicate summary JSON, two unexplained 8-class event files for 132831 and
    132877, duplicate entries in `hold_decisions.jsonl`) — researcher's call,
    nothing deleted.
18. Gaps between scheduled sync addenda (2026-10-10 to 10-12): whether runs fired
    is Unknown.
19. Release 07 git commit and tag `v0.7.0` for both vaults (prepared in this
    release; the researcher runs the commands).
20. Pre-existing: 9 garbled links in `04_literature/RELATED_WORK_MATRIX.md`
    remain, by decision, pending the clean source text
    ([[17_migration/RELATED_WORK_MATRIX_FIX_PENDING]]).
