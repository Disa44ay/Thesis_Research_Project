---
type: architecture
status: as-trained
release: "Release 07"
date: "2026-10-01 to 2026-10-03"
evidence: "SECONDARY (design); parameter counts SECONDARY from Drive result JSONs read 2026-10-05"
sources:
  - "Project memory overview.md, 'N3 architecture/build strategy', B-sections"
  - "claude/HANDOUT_DRAFT_TEXT_2026-10-05.md §5"
  - "claude/LIMITATIONS_2026-10-04.md (parameter counts)"
  - "BAA_B0-B5_Results.xlsx Decision Log sheet"
related:
  - "[[08_experiments/PHASE_4_MODEL_AND_EXPERIMENT_MATRIX]]"
  - "[[14_decisions/2026-10-01 - One Config Driven Model Class]]"
  - "[[14_decisions/2026-10-01 - Keep Model Capacity Small]]"
  - "[[28_model_training/TRAINING_INFRASTRUCTURE]]"
  - "[[docs/diagrams/architecture/b0_b5_model_family_r07]]"
---

# B0–B5 model family, as trained

## Shared spine (B1–B5)

One config-driven model class with flags `use_visual`, `use_state`,
`use_relations`, `relation_mode` (flat | graph). Same temporal encoder and
query decoder in every variant:

- Temporal encoder: Transformer over the observation window (4 layers in the
  B1 pilot).
- Decoder: fixed set of learned queries; each query predicts actionness, class
  and normalised time within the 5 s anticipation window (FAANTRA-style output).
  Query budget = train-fold max `baa_action_count` + 5, asserted to cover the
  test fold too.
- Matching: Hungarian, class-probability cost and normalised-time cost
  weighted 1.0 / 1.0.

## Variants

| Variant | Inputs | Parameters (trained) |
|---|---|---|
| B0 statistical floor | none; class frequencies and per-class mean time from training data | — (no learned weights) |
| B1 visual-only | N2 features (5 FPS ResNet-18, 512-d) | 1,410,191 |
| B2 game-state-only | per-player position and velocity (4 values) through a small per-player MLP, masked-mean pooled over present players; presence is the mask only, role and team are NOT inputs (corrected 2026-11-08 from `N3_Train.ipynb` `PlayerStateEncoder`) | 1,349,967 |
| B3 simple fusion | B1 + B2 inputs concatenated | 1,448,527 |
| B4 flat relations | B3 + 1,785-d pairwise relation vector (595 pairs × distance, same-team, relative speed; padded to 35 slots; validity mask), projected down before fusion | 1,587,535 |
| B5 relation-aware | B3 + one masked multi-head self-attention layer (+ residual LayerNorm) over each present player's position and velocity, mean-pooled; no precomputed pair features and no team information (corrected 2026-11-08 from `GraphRelationEncoder`) | 1,531,855 |

**Corrected 2026-11-08:** B4 and B5 do NOT see the same information. B4 gets hand-crafted pair features including a same-team flag; B5 learns relations from raw position/velocity only. They differ in input and encoder. (Previous text: "B4 and B5 see the same information; only its structure differs.") That is the
controlled pair RQ2 needs ([[14_decisions/2026-09-30 - All Six Variants Required]]).

Parameter counts were read from the Drive result JSONs (B*_fold0) by the
2026-10-05 chat. The earlier "5.4M parameters" figure is wrong for the
trained models ([[30_failures_and_fixes/BUG_DOCUMENTATION_STATUS_DRIFT]]).

## Why this shape

- Frozen features + small trainable temporal model: the Release 04 design
  rule in [[08_experiments/PHASE_4_MODEL_AND_EXPERIMENT_MATRIX]].
- Small on purpose: 9,928 windows and 27 HEADER events; capacity was never the
  bottleneck ([[14_decisions/2026-10-01 - Keep Model Capacity Small]]).
- One class, flags only: later ablations become flag combinations, not new
  code ([[14_decisions/2026-10-01 - One Config Driven Model Class]]).

## Not documented in any source read for this release

Exact layer counts and hidden widths of the state encoder, the B4 projection
and the B5 relation encoder; the main-protocol metric's exact tolerance set.
They live in `N3_Train.ipynb`, which is not in the Project. **Unknown here.**
