---
type: result
status: final-for-thesis
release: "Release 07"
date: 2026-10-03
evidence: VERIFIED
sources:
  - "Drive Thesis_Project_v12/artifacts/n3_train/final_summary.json (file id 1nuS-mePYfe2-MXlXfAjQCaqwMnt75lwg), read 2026-10-14"
related:
  - "[[29_results_and_evidence/RESULTS_INDEX]]"
  - "[[28_model_training/EVALUATION_PROTOCOL]]"
  - "[[29_results_and_evidence/PAIRWISE_SIGNIFICANCE]]"
  - "[[29_results_and_evidence/RQ1_ANSWER]]"
  - "[[29_results_and_evidence/RQ2_ANSWER]]"
---

# B0–B5 results, main protocol

Five-fold grouped CV by match (folds in [[28_model_training/N3_PREFLIGHT]]),
9 matches, 9,928 windows. Single training run per variant per fold. Mean and
std over folds (ddof = 1). Values rounded to 4 places from the JSON.

## mAP10 (10 classes)

| Variant | fold 0 | fold 1 | fold 2 | fold 3 | fold 4 | mean ± std |
|---|---|---|---|---|---|---|
| B0 floor | 0.0704 | 0.0678 | 0.0614 | 0.0668 | 0.0719 | 0.0677 ± 0.0041 |
| B1 visual | 0.1146 | 0.1234 | 0.1360 | 0.1221 | 0.1391 | 0.1270 ± 0.0102 |
| B2 state | 0.1225 | **0.1542** | 0.1361 | 0.1238 | 0.1384 | **0.1350** ± 0.0129 |
| B3 fusion | 0.1272 | 0.1271 | **0.1394** | **0.1361** | 0.1374 | 0.1334 ± 0.0059 |
| B4 flat relations | 0.1305 | 0.1111 | 0.1368 | 0.1184 | 0.1324 | 0.1258 ± 0.0107 |
| B5 relation-aware | **0.1309** | 0.1316 | 0.1331 | 0.1182 | 0.1287 | 0.1285 ± 0.0060 |

Bold = best of B1–B5 in that fold. B1 is best in fold 4 (0.1391).

## mAP9 (HEADER excluded)

| Variant | fold 0 | fold 1 | fold 2 | fold 3 | fold 4 | mean ± std |
|---|---|---|---|---|---|---|
| B0 | 0.0782 | 0.0754 | 0.0682 | 0.0742 | 0.0798 | 0.0752 ± 0.0045 |
| B1 | 0.1256 | 0.1363 | 0.1475 | 0.1345 | 0.1534 | 0.1395 ± 0.0110 |
| B2 | 0.1351 | 0.1488 | 0.1473 | 0.1360 | 0.1472 | 0.1429 ± 0.0067 |
| B3 | 0.1397 | 0.1367 | 0.1523 | 0.1434 | 0.1472 | 0.1439 ± 0.0062 |
| B4 | 0.1438 | 0.1230 | 0.1475 | 0.1263 | 0.1416 | 0.1364 ± 0.0110 |
| B5 | 0.1452 | 0.1453 | 0.1413 | 0.1295 | 0.1397 | 0.1402 ± 0.0065 |

On mAP9, B3 (0.1439) is narrowly ahead of B2 (0.1429): the B2-over-B3 order
on mAP10 depends on HEADER. B2 fold 1 is the only case where mAP9 < mAP10.

**Re-verified 2026-10-27** (Phase 3, vault reconciliation): re-read
`final_summary.json` directly from Drive (same file ID as above) and recomputed
every value in both tables above — all 6 variants, both metrics, every per-fold
value, mean, and std match the source JSON exactly to 4 decimal places. No
drift found.

## Fold wins (B beats A, of 5), computed from the per-fold values

| A → B | wins | A → B | wins |
|---|---|---|---|
| B0 → any of B1–B5 | 5 | B2 → B3 | 3 |
| B1 → B2 | 4 | B2 → B4 | 2 |
| B1 → B3 | 4 | B2 → B5 | 1 |
| B1 → B4 | 2 | B3 → B4 | 1 |
| B1 → B5 | 2 | B3 → B5 | 2 |
| | | B4 → B5 | 2 |

These match the `folds_B_better` column of
[[29_results_and_evidence/PAIRWISE_SIGNIFICANCE]].

## Reading

- Every informed variant is 1.86x (B4) to 2.00x (B2) the floor.
- Fold 1 (118575 + 132877) carries B2's lead: B2 0.1542 vs B3 0.1271.
- Fold 3 (118578 + 128057) is where B4 and B5 fall furthest below B3.
- Ranking by mean: B2 > B3 > B5 > B1 > B4. Not significant
  (see [[29_results_and_evidence/PAIRWISE_SIGNIFICANCE]]).

## Provenance note

The Excel workbook transcribed the same means; its per-fold sheet covers
B1–B4 only. B0 and B5 per-fold values appear in the vault for the first time
here, read from the JSON.

## Decisions that cite this note

- [[14_decisions/2026-11-08 - Research Questions Reframed To Three Diagnostic RQs]]
- [[14_decisions/2026-11-09 - Abstract Appendix And Acknowledgments]]
- [[14_decisions/2026-11-09 - Results Chapter Structure And Claim Wording]]
