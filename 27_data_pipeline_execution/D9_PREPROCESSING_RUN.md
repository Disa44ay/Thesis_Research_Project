---
type: execution-record
status: complete
release: "Release 07"
date: "2026-09-24 (built), 2026-09-29 (real run, 9 matches)"
evidence: SECONDARY
sources:
  - "claude/RELEASE_07_STAGING_LOG.md §7-8 (design)"
  - "claude/SESSION_SUMMARY_HELD_MATCH_AND_N2_V12_2026-09-29.md §4 (real run, parsed from the executed notebook)"
  - "claude/N3_PREFLIGHT_RESULTS_2026-09-30.md (per-match drops)"
related:
  - "[[14_decisions/2026-09-24 - D9 Clean Data Before N3]]"
  - "[[14_decisions/2026-09-24 - D5 Off-Pitch Rule R4]]"
  - "[[27_data_pipeline_execution/OFF_PITCH_ROSTER_SPEED_CHECKS]]"
  - "[[27_data_pipeline_execution/DATASET_COUNTS_LEDGER]]"
---

# D9 preprocessing and figures (N1b → N1c → N1c-v2)

## Problem

The researcher required extreme cases to be logged, flagged and removed
before N3. Whole frames cannot be deleted: that would shift the index tying
GSR frames to video feature rows and break the 30 s contiguous observation.

## Rules (constants in `preprocess_v12.py`)

| Level | Code | Rule |
|---|---|---|
| Cell | FAR (1) | more than 5 m beyond a line |
| Cell | EXTRA (2) | outside by > 1 grid cell while its team has > 11 present |
| Cell | SPEED (4) | > 12 m/s over 25 frames (guard; flags nothing in current data) |
| Frame | TEAM_LOW (1) | a team has ≤ 8 present after cell removal |
| Frame | TOTAL_LOW (2) | < 20 present after cell removal |
| Window | keep_clean | usable and no flagged frame inside the observation span |

Cells are switched off in the presence mask; frames are flagged; windows are
dropped. Original arrays are never changed. `verify()` checks equal shapes,
identical positions, cleaned mask inside raw mask, every removal explained.

## Notebook lineage

- **N1b** (`V12_N1b_preprocess_flags_clean.ipynb`): built and unit-tested on
  synthetic arrays; superseded by N1c, kept for history.
- **N1c** (`V12_N1c_preprocess_and_visualize.ipynb`, + `viz_v12.py`,
  `viz_align_v12.py`): same preprocessing plus figures — raw data, held
  matches, before/after, alignment, events and windows. Frames are picked by
  rule (longest episode per flag type; 25th/50th/75th percentile PASS events),
  not by hand.
- **N1c-v2** (`V12_N1c_v2_decision_preprocess_and_visualize.ipynb`, 91 cells,
  from a different chat): records the held-match decision, runs D9 and the
  figures. Its executed output was parsed cell by cell on 2026-09-29/30.

## Real result (N1c-v2, 9 matches, `problems: none`)

- 18 halves, 1,261,874 frames.
- 19,345 of 27,742,568 present cells removed: 19,034 FAR + 311 EXTRA + 0 SPEED.
- 393 frames flagged.
- Windows: **9,972 usable → 9,928 keep_clean (44 dropped)**: 117092 −13,
  118575 −6, 118577 −13, 132877 −12; other five matches untouched.
- HEADER targets 27 → 27; PASS lost most (8,113 → 8,097).
- 132877: no cell flags; only frame flags (12 frames H1, 51 H2).
- 43 figures; index at `Thesis_Project_v12/docs/images/FIGURE_INDEX_v12.md`.
  Outputs at `Thesis_Project_v12/artifacts/n1/preprocessed/`.

## Issues found

- `fig_class_census_full` crashed with a shape mismatch and was patched at
  runtime, then at the source on 2026-09-30
  ([[30_failures_and_fixes/BUG_FIG_CLASS_CENSUS_SHAPE]]).
- Every row in the figure manifests carries the same `common_sha12`
  (`6434525c3877`), which looks like a placeholder bug in the manifest script
  (Drive inventory 2026-10-04). **Requires confirmation.**
- The figure manifests cite `RELEASE_07_STAGING_LOG.md`, which lives only in
  the claude.ai Project, not on Drive.

## Validation note

An earlier pre-flight pass computed census and folds against the pre-D9 set
(9,972) before discovering D9 had already run; all numbers were redone on
9,928 ([[28_model_training/N3_PREFLIGHT]]).
