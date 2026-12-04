---
type: result
status: verified
date: 2026-11-08
evidence: "VERIFIED: per-fold values read from raw result JSONs (20 local copies in Thesis_Project_v12/artifacts/n3_train/b4_diagnostics_t4/results/, 8 read from Drive folder 1wusImMAPQe73VPVgRQbBDVzdnPQ6thKE on 2026-11-08) and from the saved outputs of N3_B4_Diagnostics_T4_FIXED_2026-11-01.ipynb (local copy in the same folder). B3 fold 4 and B5 fold 4 taken from the 2026-11-03 spot-check in CLAUDE_SYNC_BACKFILL_2026-10-28 §13 (4 decimals)."
related:
  - "[[29_results_and_evidence/RQ2_ANSWER]]"
  - "[[14_decisions/2026-11-01 - No Defensible Claim On B4-B5 Relations Regression Yet]]"
  - "[[32_provenance_and_governance/CLAUDE_SYNC_BACKFILL_2026-10-28]]"
  - "[[14_decisions/2026-11-08 - Final Title And Research Questions]]"
---

# Full 9-fold leave-one-match-out table, and the paired dropout test that was never run

## Per-fold mAP10

Fold index = held-out match, in this order: 117092, 117093, 118575, 118576, 118577, 118578, 128057, 128058, 132877.

| Fold | B3 (no relations) | B4 (flat) | B5 (graph) | B4 + relation dropout 0.4 |
|---|---|---|---|---|
| 0 | 0.1188 | 0.1131 | 0.1238 | 0.1401 |
| 1 | 0.1418 | 0.1440 | 0.1602 | 0.1597 |
| 2 | 0.1350 | 0.1266 | 0.1405 | 0.1055 |
| 3 | 0.1290 | 0.1237 | 0.1326 | 0.1375 |
| 4 | 0.1284 | 0.0962 | 0.1407 | 0.1147 |
| 5 | 0.1458 | 0.1196 | 0.1304 | 0.1264 |
| 6 | 0.1345 | 0.1146 | 0.1307 | 0.1397 |
| 7 | 0.1491 | 0.1515 | 0.1467 | 0.1604 |
| 8 | 0.1299 | 0.1164 | 0.1629 | 0.1523 |
| **Mean** | **0.1347** | **0.1229** | **0.1409** | **0.1374** |

All four rows match the means printed by the notebook itself.

## Paired tests (n = 9)

Recomputed in pure Python on 2026-11-08 (paired t-test plus an exact two-sided Wilcoxon test by enumerating all 2^9 sign patterns). The three existing pairs reproduce the notebook's printed p-values exactly, which validates the code.

| Pair | Mean diff | Wins | t-test p | Wilcoxon p |
|---|---|---|---|---|
| B3 − B4 | +0.0118 | 7/9 | 0.0191 | 0.0195 |
| B5 − B4 | +0.0181 | 8/9 | 0.0119 | 0.0078 |
| B5 − B3 | +0.0062 | 6/9 | 0.2155 | 0.2031 |
| **B4+dropout − B4** | **+0.0145** | **8/9** | **0.0277** | **0.0547** |
| B4+dropout − B3 | +0.0027 | 6/9 | 0.6843 | 0.7344 |
| B4+dropout − B5 | −0.0036 | 4/9 | 0.5576 | 0.8203 |

## Reading

- Relation-branch dropout at rate 0.4 improves the flat encoder on 8 of 9 held-out matches. The paired t-test is significant (p = 0.028); the exact Wilcoxon test is borderline (p = 0.055).
- With dropout, B4 reaches the level of B3 and B5. It does not beat them.
- The earlier fold-0 figure of 0.1121 → 0.1497 is optimistic. It comes from the original 5-fold split's fold 0, and that fold was also used to choose the rate. Its test matches (117092 and 118576) are folds 0 and 3 here. Excluding those two folds, dropout still beats plain B4 on 6 of the remaining 7.
- This supersedes the 2026-11-03 spot-check reading ("may not survive multi-fold scrutiny"). That reading compared dropout against B5 on 3 folds; the correct comparison is dropout against plain B4 on the same 9 folds.

## Input caveat (verified from code, 2026-11-08)

- B4's relation vector holds distance, a same-team flag and relative speed for 595 slot pairs (`N3_Prep_FIXED.ipynb`, `build_b4_relation_vector`).
- B5 (`GraphRelationEncoder`) uses one masked self-attention layer over each player's position and velocity only. It sees no pair features and no team information.
- B2/B3 (`PlayerStateEncoder`) also use position and velocity only, with presence used as a mask.
- The same encoder code is used in `N3_Train.ipynb`, the retrain notebooks and this diagnostics notebook.
- So B4 versus B5 differs in both input and encoder, not encoding alone.
