---
type: experiment-record
status: complete
release: "Release 07"
date: "2026-10-03 (built), 2026-10-04 (completed)"
evidence: SECONDARY
sources:
  - "claude/NOTEBOOKS_DATA_EFFICIENCY_AND_GSR_OFFSET_2026-10-04.md §1 (taken from Drive run_20261004_153753.log and frac1.0 result JSONs)"
  - "claude/LIMITATIONS_2026-10-04.md (second-B3-run comparison)"
related:
  - "[[29_results_and_evidence/RQ1_ANSWER]]"
  - "[[29_results_and_evidence/RQ2_ANSWER]]"
  - "[[31_defensibility_and_positioning/LIMITATIONS_REGISTER]]"
---

# Data-efficiency study (B3 on 25/50/75/100 % of training matches)

## Context

Was the B0–B5 comparison made on a plateau or on a still-rising curve? The
cell existed in `N3_Train.ipynb` but had never run. It was extracted into a
standalone `Data_Efficiency_Study.ipynb` (T4 GPU is enough: the model uses
~300 MB). Dataset, models, loss, metric copied verbatim; per-epoch logging,
full history, manifest and crash-safe saving added before the run.

## Result (5/5 folds at every fraction)

| Training-match fraction | mean mAP10 | std |
|---|---|---|
| 0.25 | 0.1245 | 0.0110 |
| 0.50 | 0.1230 | 0.0056 |
| 0.75 | 0.1266 | 0.0030 |
| 1.00 | 0.1324 | 0.0092 |

**The curve has not flattened:** +0.0058 from 75 % to 100 %, a bigger step
than +0.0036 from 50 % to 75 %.

An earlier reading on 13 of 20 folds said the curve looked flat; that reading
is withdrawn. A pasted log once labelled "fraction 1.0 fold 3/4" was actually a
B2 training log and was set aside.

## Second B3 run (warning sign)

The 1.00 point is a second training of B3 on the same folds. Per fold
(0.1235, 0.1248, 0.1348, 0.1327, 0.1465) it differs from the main B3 run by
−0.0037, −0.0023, −0.0046, −0.0034, +0.0091. That spread is as large as the
gaps between models. Whether both runs used identical settings: **Requires
confirmation.** It is not a measured seed variance.

## Consequence

No variant is shown to be data-saturated, so "B4/B5 do not improve on B3" is
not architecture-conclusive. State this in the limitations
([[31_defensibility_and_positioning/LIMITATIONS_REGISTER]]).

Files: Drive `artifacts/n3_train/data_efficiency/` (manifest, logs, 20 result
JSONs; a short `run_20261003_205114.log` looks like an aborted first attempt).

## Decisions that cite this note

- [[14_decisions/2026-11-09 - Abstract Appendix And Acknowledgments]]
- [[14_decisions/2026-11-09 - Results Chapter Structure And Claim Wording]]
