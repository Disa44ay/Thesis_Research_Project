---
type: index
status: active
release: "Release 07"
updated: 2026-10-14
related:
  - "[[START_HERE]]"
  - "[[28_model_training/MODEL_TRAINING_INDEX]]"
  - "[[31_defensibility_and_positioning/DEFENSIBILITY_INDEX]]"
---

# Results and Evidence — Index (Release 07)

## Headline (main protocol, 5 folds, mean mAP10)

B0 0.0677 · B1 0.1270 · B2 **0.1350** · B3 0.1334 · B4 0.1258 · B5 0.1285.
Every informed variant is about 1.9–2.0x the statistical floor. **No pairwise
difference among B1–B5 is statistically significant** (all Holm p = 1.0;
smallest raw p = 0.125, B1 vs B3). Read every comparison as a fold-level trend.

## Notes

| Note | What it holds | Evidence |
|---|---|---|
| [[29_results_and_evidence/B0_B5_MAIN_PROTOCOL_RESULTS]] | per-fold mAP10/mAP9, all six variants | VERIFIED |
| [[29_results_and_evidence/OFFICIAL_PROTOCOL_RESULTS]] | official SoccerNet scorer, fold-mean and pooled, per class | VERIFIED |
| [[29_results_and_evidence/PAIRWISE_SIGNIFICANCE]] | all 10 Wilcoxon tests, Holm | VERIFIED |
| [[29_results_and_evidence/RQ1_ANSWER]] | does game state help? | derived from the above |
| [[29_results_and_evidence/RQ2_ANSWER]] | do relations help beyond flat state? | derived from the above |
| [[29_results_and_evidence/PER_CLASS_AND_FOLD_DIAGNOSTICS]] | per-class deltas, density correlations | mixed (labelled) |
| [[29_results_and_evidence/TRAINING_DYNAMICS]] | convergence length, parameter counts | SECONDARY |
| [[29_results_and_evidence/DATA_EFFICIENCY_STUDY]] | B3 on 25/50/75/100 % of training matches | SECONDARY |
| [[29_results_and_evidence/GSR_ZERO_OFFSET_PIXEL_CHECK]] | is game state aligned with video? | SECONDARY |
| [[29_results_and_evidence/RESULTS_WORKBOOK]] | what the Excel workbook contains, and its known gaps | VERIFIED (file opened) |

## Where the primary files live

Drive `Thesis_Project_v12/artifacts/n3_train/` (result JSONs, N4 files),
`.../data_efficiency/`, `.../artifacts/gsr_offset_check/`. The workbook
`BAA_B0-B5_Results.xlsx` is in the claude.ai Project files and is meant to be
copied to Drive `Thesis_Project_v12`; it is deliberately not stored in this
vault. See [[32_provenance_and_governance/SOURCE_STORES_MAP]].
