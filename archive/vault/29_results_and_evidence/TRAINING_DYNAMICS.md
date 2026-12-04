---
type: result
status: descriptive
release: "Release 07"
date: "2026-10-02 to 2026-10-03"
evidence: SECONDARY
sources:
  - "BAA_B0-B5_Results.xlsx, Fold Comparison and Charts & Findings sheets (opened 2026-10-14)"
  - "Project memory overview.md, B1/B2/B3 complete sections"
  - "claude/DEFENSIBILITY_ASSESSMENT_2026-10-04.md (convergence and task-weight pattern)"
  - "claude/GOVERNANCE_RESOLUTION_2026-10-06.md (B5 fold 0 epochs)"
related:
  - "[[28_model_training/TRAINING_INFRASTRUCTURE]]"
  - "[[29_results_and_evidence/RESULTS_WORKBOOK]]"
---

# Training dynamics

Descriptions of how training behaved. None of this is evidence for a
mechanism.

## Convergence length (epochs to early stop)

| Fold | B1 | B2 | B3 | B4 |
|---|---|---|---|---|
| 0 | 26 | 13 | 10 | 10 |
| 1 | 22 | 11 | 12 | 8 |
| 2 | 17 | **27** | 16 | 10 |
| 3 | 21 | 20 | **28** | 12 |
| 4 | 21 | 19 | 14 | **17** |
| mean | 21.4 | 18.0 | 16.0 ± 7.1 | 11.4 |

B5: fold 0 ran 14 epochs (Drive JSON read 2026-10-06); other folds' epoch
counts are not in any Project file. Reported pattern: B5 needs about as long as
B1, with a similarly high learned task weight.

The long runs (B2 fold 2, B3 fold 3, B4 fold 4) kept setting new best raw
validation losses in small steps late into training (B3 fold 3: best 0.5951 at
epoch 22). The slow fold differs per variant, which argues against one match
being universally hard.

## Losses and weights

- B1 raw train/val loss plateaued early around 0.58–0.65, train and val close
  in every fold: capacity-limited by design, no overfitting.
- No overfitting in any fold of B1–B4; no NaN after the fix.
- B4 converged fastest with the lowest learned task weight (0.69); its
  uncertainty weights stayed in 0.57–0.94.

## Parameters (from Drive result JSONs, read 2026-10-05)

B1 1,410,191 · B2 1,349,967 · B3 1,448,527 · B4 1,587,535 · B5 1,531,855.
B0 has none.

## Gaps

The workbook's Epoch Data sheet holds B1–B4 only (364 rows); no B5 epoch
history, no B0 per-fold values in it. The Drive result JSONs hold full epoch
histories for all trained variants.
