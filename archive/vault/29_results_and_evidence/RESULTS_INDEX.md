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
difference among B1–B5 is statistically significant**, at fold level (n = 5,
all Holm p = 1.0; smallest raw p = 0.125, B1 vs B3) or at the stronger
match level (n = 9, all Holm p = 1.0; smallest raw p = 0.0742, B1 vs B3) — see
[[29_results_and_evidence/MATCH_LEVEL_SIGNIFICANCE_N9]]. Read every comparison
as a trend. Bootstrap CIs at n = 9 do support B1-vs-B2 and B1-vs-B3
directionally (exclude zero) without reaching formal significance.

## Update 2026-10-28 (Phase 3 vault reconciliation)

A parallel workstream (2026-10-18/20, not captured in any processed chat log)
ran match-level significance and several causal ablation/robustness probes
directly against Drive. Discovered during a Drive folder inventory pass and
added per explicit user instruction. See the two new notes below.

## Notes

| Note | What it holds | Evidence |
|---|---|---|
| [[29_results_and_evidence/B0_B5_MAIN_PROTOCOL_RESULTS]] | per-fold mAP10/mAP9, all six variants | VERIFIED |
| [[29_results_and_evidence/OFFICIAL_PROTOCOL_RESULTS]] | official SoccerNet scorer, fold-mean and pooled, per class | VERIFIED |
| [[29_results_and_evidence/PAIRWISE_SIGNIFICANCE]] | all 10 Wilcoxon tests, Holm, n = 5 folds (superseded as a significance claim, not as data) | VERIFIED |
| [[29_results_and_evidence/MATCH_LEVEL_SIGNIFICANCE_N9]] | same 10 tests + bootstrap CIs, n = 9 matches — canonical significance result | VERIFIED |
| [[29_results_and_evidence/CAUSAL_ABLATION_PROBES]] | zero/shuffle ablation, multiseed robustness, state dose-response, fusion-mechanism check | VERIFIED (mostly) |
| [[29_results_and_evidence/ERROR_TAXONOMY_PASS_DRIVE]] | hit/miss/confusion/FP taxonomy for PASS and DRIVE at a fixed threshold | VERIFIED |
| [[29_results_and_evidence/TRAIN_TEST_GENERALIZATION_GAP]] | train vs test mAP10 gap, B3/B4/B5 — no overfitting signal | VERIFIED |
| [[29_results_and_evidence/BACKBONE_CHOICE_PROBE]] | 6-backbone comparison; ResNet-18 scores highest on a small probe | numbers VERIFIED; "scores highest" downgraded to open question 2026-10-28, see its own caveat |
| [[29_results_and_evidence/B2_B5_RETRAIN_2026-11-01]] | B2–B5 retrained with a normalization fix on unified 5fps features; ranking held, B4/B5-vs-B3 regression open | per-fold numbers VERIFIED; causal mechanism explicitly not established |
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
