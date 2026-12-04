---
type: execution-record
status: complete-locked
release: "Release 07"
date: 2026-09-30
evidence: SECONDARY
sources:
  - "claude/N3_PREFLIGHT_RESULTS_2026-09-30.md (tables persisted on Drive at artifacts/diagnostics/n3_preflight/, _FINAL versions)"
  - "Project memory areas/v12_track.md, 'N3 pre-flight'"
related:
  - "[[14_decisions/2026-09-30 - Five Fold Grouped Cross Validation]]"
  - "[[14_decisions/2026-09-30 - Class Weights Sqrt Inverse Capped 10x]]"
  - "[[27_data_pipeline_execution/DATASET_COUNTS_LEDGER]]"
  - "[[30_failures_and_fixes/BUG_BAS_CENSUS_DUPLICATE]]"
---

# N3 pre-flight: census, class weights, folds, cost

## Context

Training would run on a borrowed, costly A100 account. Anything wrong in the
fold split, loss weights or window count is free to catch on CPU and expensive
to catch later. CPU notebook against `common_v12.py`, release lock `325bd4c5`.

## A. Census (on the D9-cleaned 9,928 windows)

Raw events, 9 matches, 10 classes, duplicates removed: 18,806; HEADER 27.
Window targets: PASS 8,097 · DRIVE 7,208 · HIGH PASS 998 · OUT 673 ·
CROSS 365 · THROW IN 325 · BALL PLAYER BLOCK 313 · PLAYER SUCCESSFUL TACKLE 278
· SHOT 230 · HEADER 27. Matches `preprocess_summary.json` class by class.

A duplicate-overcount bug was found and fixed here
([[30_failures_and_fixes/BUG_BAS_CENSUS_DUPLICATE]]); `common_v12.py`
0.5.0 → 0.5.1.

## B. Class-weight tensor (locked)

sqrt-inverse-frequency, normalised so the frequency-weighted mean is 1.0,
capped at 10x. Class order PASS, DRIVE, HEADER, HIGH PASS, OUT, CROSS,
THROW IN, SHOT, BALL PLAYER BLOCK, PLAYER SUCCESSFUL TACKLE:

`[0.638669, 0.676909, 6.386689, 1.819167, 2.215289, 3.008094, 3.187838, 3.78943, 3.248371, 3.446795]`

Uncapped sqrt ratio 17.5x; full inverse ratio 304.9x. The cap moves HEADER
from 11.073 to 6.386. Reasons:
[[14_decisions/2026-09-30 - Class Weights Sqrt Inverse Capped 10x]].
Open: an earlier note quoted an uncapped HEADER weight of 10.99, unexplained
against 11.073.

## C. 5-fold grouped assignment (locked)

Greedy: largest remaining match to the smallest fold, max 2 matches per fold.

| Fold | Test matches | Train windows | Test windows | Test HEADER |
|---|---|---|---|---|
| 0 | 118576, 117092 | 7,724 | 2,204 | 6 |
| 1 | 118575, 132877 | 7,715 | 2,213 | 7 |
| 2 | 118577, 128058 | 7,715 | 2,213 | 5 |
| 3 | 118578, 128057 | 7,721 | 2,207 | 6 |
| 4 | 117093 | 8,837 | 1,091 | 3 |

No fold has zero test HEADER (checked). Fold 4 trains on 89.0 % of windows;
the others ~77.7 %. An earlier pre-D9 grouping (fold 2 = 118577 + 132877) is
superseded.

## D. Cost floor (B1 timing, real per-fold window counts)

E = 10 epochs/fold → 5.92 CU; E = 20 → 11.81 CU; E = 30 → 17.70 CU.
Training only, B1 only; fusion variants were untimed and cost more.

## E. Two open items closed

- Feature row j = video frame 5j (not 5j + 1), re-confirmed on 132877.
- D9 had already run on 2026-09-29. This pass first computed A–D on the
  pre-D9 set (9,972), caught it mid-session, and redid everything on 9,928.
  The pre-D9 tables stay on Drive without the `_FINAL` suffix; do not use them.

## Cross-check with a parallel chat (2026-10-01)

Another chat building the training loop had read the v1.0 `common.py`. Four
of its claims were checked live against `common_v12.py` 0.5.1:
`save_table`/`log_event` signatures, `ROLE_CODE = {'player': 0, 'goalkeeper': 1}`,
the `Checkpoint` class, and the variable-slot docstring. All matched.
