---
type: current-state
status: active
updated: 2026-10-14
release: "Release 07"
related:
  - "[[START_HERE]]"
  - "[[31_defensibility_and_positioning/OPEN_ITEMS]]"
  - "[[29_results_and_evidence/RESULTS_INDEX]]"
  - "[[29_results_and_evidence/B2_B5_RETRAIN_2026-11-01]]"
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

## Update 2026-11-01 (Release 09 — B2–B5 retrain)

- B2–B5 were retrained on Colab Pro A100 with two changes bundled in: the
  unified 5fps visual-feature re-extraction, and a normalization fix
  (position/velocity/relation inputs had no normalization at all before
  this). [[29_results_and_evidence/B2_B5_RETRAIN_2026-11-01]]
- **Ranking by mean mAP10 held**: B2 > B3 > B5 > B4, same as the original
  run, every variant's new number inside the original run's own per-fold
  spread. B2 rose (+0.0102); B4/B5 regressed slightly vs. B3.
- **Open, not closed**: whether B4/B5's regression means anything about
  relation-aware modelling is explicitly undecided — the researcher
  rejected a draft claim either direction ("we dont know why it happened
  so its not defensible"). A diagnostic notebook
  (`N3_B4_Diagnostics_T4.ipynb`) is running to test this.
  [[14_decisions/2026-11-01 - No Defensible Claim On B4-B5 Relations Regression Yet]]
- **Do not cite RQ2's "no overall gain from relations" finding below as
  now contradicted or confirmed by this retrain** — both the original
  finding and this retrain's correlation stand side by side until the
  diagnostic resolves either way.
- One infra incident during the run (a fold's files lost on Drive sync,
  caught and re-run) — [[30_failures_and_fixes/BUG_COLAB_DRIVE_FUSE_WRITE_VERIFICATION]].

## Previous state

Release 06 state ("N1 not yet packaged; tracking-sync gap open") is in git at
`v0.6.0`. The tracking-sync gap is closed by the cross-chat ledger.
