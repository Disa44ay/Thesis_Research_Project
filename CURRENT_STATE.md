---
type: current-state
status: active
updated: 2026-10-14
release: "Release 07"
related:
  - "[[START_HERE]]"
  - "[[31_defensibility_and_positioning/OPEN_ITEMS]]"
  - "[[29_results_and_evidence/RESULTS_INDEX]]"
---

# Current State (Release 07, as of 2026-10-14)

## What this project is

A thesis testing whether synchronized player game state improves short-horizon
Ball Action Anticipation over visual-only models, via a B0–B5 comparison on
SoccerTrack v2.

## Confirmed

- **Dataset pinned:** HF commit `325bd4c5…`, lock_sha256 `12384556…0767ab`
  (2026-09-24). [[27_data_pipeline_execution/V12_RELEASE_LOCK]]
- **Usable set:** 9 matches, 18 halves, 9,928 cleaned windows; 132831
  excluded; 132877 released 2026-09-29.
  [[27_data_pipeline_execution/DATASET_COUNTS_LEDGER]]
- **All six variants trained** on 5 grouped folds (2026-10-02/03) and
  aggregated (N4, 2026-10-03). Primary files on Drive; key ones re-read
  2026-10-14.
- **Main-protocol mean mAP10:** B0 0.0677 · B1 0.1270 · B2 0.1350 · B3 0.1334
  · B4 0.1258 · B5 0.1285. [[29_results_and_evidence/B0_B5_MAIN_PROTOCOL_RESULTS]]
- **No pairwise B1–B5 difference is significant** (10 Wilcoxon tests, Holm
  p = 1.0). [[29_results_and_evidence/PAIRWISE_SIGNIFICANCE]]
- **RQ1:** consistent directional benefit from game state, not confirmed.
  **RQ2:** no overall gain from relations at this scale; class-conditional
  pattern. [[29_results_and_evidence/RQ1_ANSWER]], [[29_results_and_evidence/RQ2_ANSWER]]
- **Data-efficiency curve still rising** at 100 %.
- **GSR zero offset:** supported by a small pixel check, not proven.
- **Verdict:** defensible for the thesis bar.
  [[31_defensibility_and_positioning/DEFENSIBILITY_VERDICT]]

## Open (top items)

1. Write the thesis (deadline roughly late Oct–Nov 2026).
2. Anticipation-vs-spotting sentence in related work; FOOTPASS re-added.
3. Objective 5 demo status: Unknown.
4. Optional strengthening: seed repeats, paired GSR test, replication.
5. Records: workbook re-export, handout PDF rebuild, protocol v3 in the
   scheduled task, git commit and tag of this release.

Full list: [[31_defensibility_and_positioning/OPEN_ITEMS]].

## Which other records are stale

`claude/CURRENT_STATE.md` (body), `RELEASE_07_STAGING_LOG.md` §2 and §9–10,
the workbook's text sheets, and `handout.pdf` lag behind this note.
[[30_failures_and_fixes/BUG_DOCUMENTATION_STATUS_DRIFT]].

## Previous state

Release 06 state ("N1 not yet packaged; tracking-sync gap open") is in git at
`v0.6.0`. The tracking-sync gap is closed by the cross-chat ledger.
