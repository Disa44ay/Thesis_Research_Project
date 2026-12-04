# Six models and the first run

[Roadmap](../README.md) | [Previous: Inputs and folds](04-inputs-and-folds.md) | [Next: The missing normalization](06-normalization-and-second-run.md)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/diagrams/model-ladder-dark.svg">
  <img alt="Shared architecture of models B1 to B5" src="../assets/diagrams/model-ladder.svg">
</picture>

## How they were built

- [All six are needed](../archive/vault/14_decisions/2026-09-30%20-%20All%20Six%20Variants%20Required.md): B4 and B5 were planned as a controlled pair of relation encoders. Their inputs are not fully equal, see [open work](08-claims-and-open-work.md#open-work).
- [One model class with switches](../archive/vault/14_decisions/2026-10-01%20-%20One%20Config%20Driven%20Model%20Class.md), so the variants differ only in their inputs.
- [Trained in question order](../archive/vault/14_decisions/2026-10-01%20-%20Build%20Order%20Follows%20RQ%20Dependency.md), B0 first.
- [Kept small](../archive/vault/14_decisions/2026-10-01%20-%20Keep%20Model%20Capacity%20Small.md), 1.35M to 1.59M parameters. Data was the limit.
- [Equal matching costs, learned loss weights](../archive/vault/14_decisions/2026-10-01%20-%20Matching%20Costs%20And%20Uncertainty%20Loss%20Weighting.md).
- [Early stopping on the unweighted validation loss](../archive/vault/14_decisions/2026-10-01%20-%20Early%20Stopping%20On%20Raw%20Validation%20Loss.md).
- [Ablations dropped from the thesis](../archive/vault/14_decisions/2026-10-01%20-%20Thesis%20Scope%20Cuts.md) to fit the schedule.

| Setting | Value |
|---|---|
| Optimizer | AdamW, learning rate 1e-4 |
| Batch | 16 windows |
| Epochs | up to 60, patience 5 |
| Width | 128, 4 attention heads |
| Encoder and decoder layers | 4 and 2 |

Source: [report table `tab:hyper`](../archive/vault/10_writing/overleaf_report/chapters/03_methodology.tex).

## First run

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/diagrams/results-dark.svg">
  <img alt="Bar chart of mAP10 and mAP9 for B0 to B5" src="../assets/diagrams/results.svg">
</picture>

| Model | Parameters | mAP10 | mAP9 |
|---|---|---|---|
| B0, none | 0 | 0.0677 ± 0.0041 | 0.0752 ± 0.0045 |
| B1, video | 1,410,191 | 0.1270 ± 0.0102 | 0.1395 ± 0.0110 |
| B2, game state | 1,349,967 | 0.1350 ± 0.0129 | 0.1429 ± 0.0067 |
| B3, both | 1,448,527 | 0.1334 ± 0.0059 | 0.1439 ± 0.0062 |
| B4, flat relations | 1,587,535 | 0.1258 ± 0.0107 | 0.1364 ± 0.0110 |
| B5, attention | 1,531,855 | 0.1285 ± 0.0060 | 0.1402 ± 0.0065 |

Source: [report table `tab:ladder`](../archive/vault/10_writing/overleaf_report/chapters/03_methodology.tex), [report table `tab:res_main`](../archive/vault/10_writing/overleaf_report/chapters/04_results.tex).

The official SoccerNet scorer was run [as a labelled reference](../archive/vault/14_decisions/2026-10-01%20-%20Official%20Scorer%20As%20Labelled%20Reference%20Only.md):

| Model | Main protocol | Official, fold mean | Official, pooled |
|---|---|---|---|
| B1 | 0.1270 | 0.1323 | 0.1258 |
| B2 | 0.1350 | 0.1457 | 0.1432 |
| B3 | 0.1334 | 0.1435 | 0.1317 |
| B4 | 0.1258 | 0.1389 | 0.1331 |
| B5 | 0.1285 | 0.1411 | 0.1293 |

Source: [report table `tab:res_official`](../archive/vault/10_writing/overleaf_report/chapters/04_results.tex).

Both scorers put B2 first. Below that the order changes with the scorer, so no ranking among the others is stable.

## What broke

| Failure | Effect on results |
|---|---|
| [Wrong time field pushed targets to 0 or 1](../archive/vault/30_failures_and_fixes/BUG_TIME_TARGET_FIELD.md) | First B0 numbers discarded |
| [NaN in empty player slots crashed B2 and B3](../archive/vault/30_failures_and_fixes/BUG_NAN_LEAK_STATE_INPUTS.md) | Retrained |
| [The weighted loss went negative](../archive/vault/30_failures_and_fixes/BUG_UNCERTAINTY_LOSS_UNBOUNDED.md) | Stopping rule changed |
| [The AP sweep stopped at actionness 0.5](../archive/vault/30_failures_and_fixes/BUG_AP_SCORE_THRESHOLD.md) | Fixed before final numbers |
| [Too few queries could silently cap recall](../archive/vault/30_failures_and_fixes/BUG_QUERY_BUDGET_TRAIN_ONLY.md) | Guarded by an assert |
| [Paired tests matched folds by list position](../archive/vault/30_failures_and_fixes/BUG_FOLD_PAIRING_BY_POSITION.md) | Fixed before final tests |
| [Integer and string keys mixed, twice](../archive/vault/30_failures_and_fixes/BUG_PER_CLASS_KEY_MISMATCH.md) | Fixed before final tables |
| [Match id type mismatch, caught in review](../archive/vault/30_failures_and_fixes/BUG_N4_MATCH_ID_TYPE.md) | None |

## Code

- [N3_Train](../notebooks/3_training/N3_Train.ipynb)

---

[Roadmap](../README.md) | [Previous: Inputs and folds](04-inputs-and-folds.md) | [Next: The missing normalization](06-normalization-and-second-run.md)
