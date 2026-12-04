# Inputs and folds

[Roadmap](../README.md) | [Previous: Data audit and cleaning](03-data-audit.md) | [Next: Six models and the first run](05-models-and-first-run.md)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/diagrams/pipeline-dark.svg">
  <img alt="Data flow from video, game state and ball actions to training windows" src="../assets/diagrams/pipeline.svg">
</picture>

## One window

- 150 steps: 30 s at 5 Hz.
- Video: a frozen ResNet-18 vector of 512 values per step, [locked early](../archive/vault/14_decisions/2026-09-22%20-%20N2%20Visual%20Feature%20Spec%20Locked.md) so finished work stayed valid.
- Game state: position and velocity for up to 35 player slots.
- Pair features, B4 only: distance, same team and relative speed for 595 pairs, [fixed here](../archive/vault/14_decisions/2026-10-01%20-%20Relation%20And%20Velocity%20Feature%20Spec.md).
- Velocity uses the same 25-frame lag as the speed check, so the two cannot disagree.

## Classes and scores

- [10 classes first, 9 second](../archive/vault/14_decisions/2026-09-24%20-%20D6%20Ten%20Class%20Primary%20Nine%20Class%20Secondary.md). HEADER appears only 27 times, so mAP9 drops it.
- [Square-root inverse-frequency weights, capped at 10x](../archive/vault/14_decisions/2026-09-30%20-%20Class%20Weights%20Sqrt%20Inverse%20Capped%2010x.md). HEADER gets 6.386689.

## Two test protocols

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/diagrams/protocols-dark.svg">
  <img alt="The five-fold protocol and the nine-match protocol" src="../assets/diagrams/protocols.svg">
</picture>

- [Five folds grouped by match](../archive/vault/14_decisions/2026-09-30%20-%20Five%20Fold%20Grouped%20Cross%20Validation.md) for the main results.
- With 5 folds a paired Wilcoxon test cannot go below p = 0.0625. We knew that when we chose it.
- For relations we added nine leave-one-match-out folds.

| Test fold | Matches |
|---|---|
| 0 | 117092, 118576 |
| 1 | 118575, 132877 |
| 2 | 118577, 128058 |
| 3 | 118578, 128057 |
| 4 | 117093 |

Source: [report table `tab:matches`](../archive/vault/10_writing/overleaf_report/chapters/03_methodology.tex).

## Code

- [N2_visual_features](../notebooks/2_video_features/N2_visual_features.ipynb), [N2_v12_132877_extract](../notebooks/2_video_features/N2_v12_132877_extract.ipynb) with [n2_v12.py](../code/pipeline/n2_v12.py)
- [N2_Visual_10fps_Full](../notebooks/2_video_features/N2_Visual_10fps_Full.ipynb): extracted, never used for training
- [N3_Prep_FIXED](../notebooks/3_training/N3_Prep_FIXED.ipynb): windows, folds, game-state and relation inputs

---

[Roadmap](../README.md) | [Previous: Data audit and cleaning](03-data-audit.md) | [Next: Six models and the first run](05-models-and-first-run.md)
