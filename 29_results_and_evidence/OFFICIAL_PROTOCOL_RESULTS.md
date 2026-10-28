---
type: result
status: final-for-thesis
release: "Release 07"
date: 2026-10-03
evidence: VERIFIED
sources:
  - "Drive Thesis_Project_v12/artifacts/n3_train/official_faantra_protocol_scores.json (file id 1VLjUF1XMZlci45XsM_t9ZTgK9U-UkuQg), read 2026-10-14"
related:
  - "[[28_model_training/EVALUATION_PROTOCOL]]"
  - "[[14_decisions/2026-10-01 - Official Scorer As Labelled Reference Only]]"
  - "[[29_results_and_evidence/B0_B5_MAIN_PROTOCOL_RESULTS]]"
---

# Official SoccerNet (FAANTRA-protocol) scorer results

**For internal cross-checking only. Not a head-to-head with FAANTRA's published
numbers** (different camera domain, matches and scale). B0 is not run through
this scorer.

## mAP10

| Variant | fold 0 | fold 1 | fold 2 | fold 3 | fold 4 | fold-mean ± std | pooled |
|---|---|---|---|---|---|---|---|
| B1 | 0.1190 | 0.1321 | 0.1434 | 0.1235 | 0.1438 | 0.1323 ± 0.0113 | 0.1258 |
| B2 | 0.1352 | 0.1504 | 0.1524 | 0.1431 | 0.1472 | **0.1457** ± 0.0068 | **0.1432** |
| B3 | 0.1383 | 0.1359 | 0.1490 | 0.1477 | 0.1466 | 0.1435 ± 0.0060 | 0.1317 |
| B4 | 0.1444 | 0.1180 | 0.1560 | 0.1319 | 0.1445 | 0.1389 ± 0.0145 | 0.1331 |
| B5 | 0.1459 | 0.1430 | 0.1445 | 0.1317 | 0.1404 | 0.1411 ± 0.0057 | 0.1293 |

## Per-class AP (pooled)

| Class | B1 | B2 | B3 | B4 | B5 |
|---|---|---|---|---|---|
| PASS | 0.463 | 0.434 | 0.429 | 0.459 | 0.397 |
| DRIVE | 0.446 | 0.473 | 0.434 | 0.487 | 0.466 |
| HIGH PASS | 0.100 | 0.164 | 0.106 | 0.116 | 0.109 |
| CROSS | 0.054 | 0.094 | 0.108 | 0.057 | 0.099 |
| OUT | 0.067 | 0.081 | 0.080 | 0.068 | 0.075 |
| THROW IN | 0.035 | 0.061 | 0.037 | 0.034 | 0.044 |
| SHOT | 0.026 | 0.044 | 0.051 | 0.032 | 0.035 |
| BALL PLAYER BLOCK | 0.028 | 0.030 | 0.034 | 0.029 | 0.033 |
| PLAYER SUCCESSFUL TACKLE | 0.025 | 0.027 | 0.022 | 0.026 | 0.025 |
| HEADER | 0.014 | 0.023 | 0.016 | 0.022 | 0.010 |

## Agreement with the main protocol

- Both put B2 first among B1–B5.
- They disagree below that. Main protocol: B3 > B5 > B1 > B4. Official
  fold-mean: B3 > B5 > B4 > B1. Official pooled: B4 (0.1331) > B3 (0.1317) >
  B5 > B1.
- PASS: under the official scorer B4 (0.459) is above B3 (0.429); under the
  main protocol B4 loses on PASS. Any per-class claim must name the scorer.
- PASS and DRIVE carry most of the AP; seven classes sit below 0.12 for every
  variant.

**Re-verified 2026-10-27** (Phase 3, vault reconciliation): re-read
`official_faantra_protocol_scores.json` directly from Drive (same file ID as
above). All per-fold, fold-mean ± std, pooled, and per-class values in both
tables above match the source JSON exactly. No drift found.
