---
type: execution-record
status: complete-superseded-by-v12
release: "Release 07"
date: 2026-09-22
evidence: SECONDARY
sources:
  - "Project memory areas/n1_notebook.md (written 2026-09-22)"
  - "Project memory overview.md, N1 section"
related:
  - "[[27_data_pipeline_execution/DATA_PIPELINE_INDEX]]"
  - "[[26_implementation_architecture/COMMON_PY_ARCHITECTURE]]"
  - "[[14_decisions/2026-09-22 - Match 132877 Quarantined In N1]]"
  - "[[30_failures_and_fixes/BUG_N1_COMMON_PY_FIXES]]"
---

# N1 — Acquire & Validate, first real run (v1.0 data)

## Context

First execution of the N1 notebook designed in Release 06
([[26_implementation_architecture/FOUR_NOTEBOOK_PIPELINE_DECISION]]). CPU-only,
fresh Colab and fresh Drive, `MyDrive/Thesis_Project/`. Completed end to end
on 2026-09-22.

## Implementation

- Shared module `common.py`, final version for this run **v0.3.3**,
  sha256 `23f23eff0c5bf40d009b4e2a3ed4d7fd72be3ab2752e26f1e19a2e7ddc4561aa`.
- 11 numbered cells plus ad-hoc diagnostic cells; one deferred diagnostic
  cell (D1, for 132877 H1) was never run.
- Four real bugs in `common.py` were found and fixed during the build — see
  [[30_failures_and_fixes/BUG_N1_COMMON_PY_FIXES]].

## Dataset inventory found (differs from the 2026-08-20 pilot)

| Component | Pilot snapshot 2026-08-20 | N1 run 2026-09-22 |
|---|---|---|
| video | 22 | 20 (2 stale "calibrated" duplicates removed upstream, no data loss) |
| GSR | 20 | 20 |
| BAS | 11 | 11 |
| raw | 102 | 102 |
| mot | — | 21 (new) |
| ball | — | 20 (new) |
| **total** | 155 | **194** |

All 10 match IDs present: 117092, 117093, 118575, 118576, 118577, 118578,
128057, 128058, 132831, 132877. The two new folders are assessed in
[[27_data_pipeline_execution/BALL_AND_MOT_COMPONENTS]].

## Alignment table (Cell 7)

20 halves: 14 with the 1-second PTS start, 10 with ~10 s tail loss,
9 with zero residual, 1 unexplained (132877 H1, +12 frames). This matches the
Gate E table in [[25_gate_validation/GATE_E_MULTI_MATCH_OFFSET_RESULTS]].

Not usable: 132831 H1/H2 (calibration defect,
[[22_feasibility/MATCH_132831_CALIBRATION_DEFECT]]) and 132877 H1/H2
(missing period XML, see
[[14_decisions/2026-09-22 - Match 132877 Quarantined In N1]]).
**Usable: 16 of 20 halves, 8 of 10 matches.**

## Validation

Pilot regression (Cell 8) reproduced match 117093's Release 05 numbers
exactly: 1,092 windows = 535 (H1) + 557 (H2), 2,197 BAA targets,
33 uncovered eligible actions
([[22_feasibility/BAA_BENCHMARK_CONSTRUCTION]]).

## Result

Windows (Cell 10, 8 matches): **8,917 total, 8,897 usable**.

| Match | windows / usable | BAA targets |
|---|---|---|
| 117092 | 1066 / 1065 | 2045 |
| 117093 | 1092 / 1091 | 2197 |
| 118575 | 1153 / 1151 | 2067 |
| 118576 | 1156 / 1152 | 2077 |
| 118577 | 1151 / 1148 | 1899 |
| 118578 | 1122 / 1119 | 2063 |
| 128057 | 1091 / 1089 | 1877 |
| 128058 | 1086 / 1082 | 2106 |

GSR arrays (Cell 11): all 16 usable halves OK. Slots per half ranged 22 to 33
(more than 22 because substitutes get their own slot); mean entities per frame
21.9 to 22.0. Output at `Thesis_Project/artifacts/n1/`.

## What happened next

These numbers are **superseded**. After N2 finished, the public dataset turned
out to have been revised
([[27_data_pipeline_execution/DATASET_RELEASE_DRIFT_V10_TO_V12]]) and N1 was
rerun on the v1.2 track. The 8,897 figure must not be cited as the trained
dataset; see [[27_data_pipeline_execution/DATASET_COUNTS_LEDGER]].
