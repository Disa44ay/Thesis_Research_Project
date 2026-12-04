---
type: research-answer
status: answer-for-thesis
release: "Release 07"
updated: 2026-10-14
evidence: "overall numbers VERIFIED; per-class main-protocol deltas SECONDARY"
sources:
  - "final_summary.json, official_faantra_protocol_scores.json, all_pairwise_significance_n4.json, fold_diagnostic_n4.json (Drive, read 2026-10-14)"
  - "claude/LIMITATIONS_2026-10-04.md item 1; claude/DEFENSIBILITY_ASSESSMENT_2026-10-04.md (per-class deltas)"
related:
  - "[[29_results_and_evidence/PER_CLASS_AND_FOLD_DIAGNOSTICS]]"
  - "[[29_results_and_evidence/PAIRWISE_SIGNIFICANCE]]"
  - "[[06_research_gaps/Gap - Relation Aware Player Interactions for BAA]]"
  - "[[14_decisions/2026-10-01 - Keep Model Capacity Small]]"
---

# RQ2 — does relation-aware modelling add value beyond flat state?

> RQ2: "If game state is useful, does relation-aware modeling of player
> interactions offer additional value beyond a flat representation of the same
> information?"

## Answer

**No overall gain at this model size and data size. A class-conditional
pattern underneath, which depends on the scorer. Nothing is significant.**

**Partially superseded, 2026-11-03 — see the dated update near the bottom of
this file.** The "nothing is significant" part of this statement no longer
holds for B3-vs-B4 and B4-vs-B5 specifically: a separate, larger (n=9),
matched comparison found both pairs statistically significant. Read the
2026-11-03 update before citing this answer's significance claim.

| Comparison | Main mAP10 | Folds | p (raw / Holm) |
|---|---|---|---|
| B4 flat relations vs B3 | 0.1258 vs 0.1334 (−0.0076) | B4 ahead 1/5 | 0.1875 / 1.0 |
| B5 relation-aware vs B3 | 0.1285 vs 0.1334 (−0.0049) | B5 ahead 2/5 | 0.3125 / 1.0 |
| B5 vs B4 (NOT information-matched — corrected 2026-11-08: B4 has pair features incl. same-team, B5 only raw pos/vel) | +0.0027 | B5 ahead 2/5 | 1.0 / 1.0 |

Official scorer: fold-mean puts B3 (0.1435) above B4 (0.1389) and B5 (0.1411);
pooled puts B4 (0.1331) above B3 (0.1317). The B3/B4 order depends on the
metric.

## Class-conditional pattern (main protocol, SECONDARY)

Relations help DRIVE (B4 +0.024, B5 +0.027 AP vs B3) and PLAYER SUCCESSFUL
TACKLE (+0.009, +0.007) — both classes are about one player's position relative
to another. Both also gain under the official scorer (VERIFIED: DRIVE B3 0.434
→ B4 0.487, B5 0.466; TACKLE 0.022 → 0.026, 0.025). PASS is the largest main-
protocol loss (−0.025, −0.052), but under the official scorer B4's PASS (0.459)
is above B3's (0.429) and only B5's (0.397) is below. Do not write "relations
hurt PASS" without naming the scorer.

## Is the shortfall caused by sparse relation data?

Correlation of per-fold B4/B5 − B3 with pair-valid density: r = −0.04
(p = 0.95) for B4, r = −0.53 (p = 0.36) for B5 (recomputed from
`fold_diagnostic_n4.json` in this release). **Caveat added in this release:**
pair-valid density barely varies across folds (0.3868 to 0.3878), so this test
has almost nothing to work with. The sparsity explanation is not supported, but
it was not strongly tested either. See
[[29_results_and_evidence/PER_CLASS_AND_FOLD_DIAGNOSTICS]].

## Possible reading (not tested)

The 1,785-dim flat relation vector competes for capacity in a small shared
model (B4 has the most parameters, 1,587,535, and the weakest mean).

## Update 2026-10-28 (Phase 3 vault reconciliation)

Causal ablation probes discovered during a Drive inventory pass
([[29_results_and_evidence/CAUSAL_ABLATION_PROBES]]) give a mechanistic
explanation for why B4 barely reacts to perturbing *either* modality
(−0.3% zeroing visual, −4.7% zeroing state, vs. B3's −15.6%/−7.5%): a
fusion-mechanism capacity check shows B4's gap between gated and MLP fusion
(0.0009) is far smaller than B3's (0.0057), consistent with B4's relation
branch dominating its fused representation regardless of fusion architecture
— an output-scale imbalance, not a learned preference for relations. This is
a plausible mechanism, not independently re-derived in full here (the
specific per-branch contribution-share number was tracker-reported, not
recomputed from raw per-branch activations). At n = 9 matches, no RQ2 pair
(B3 vs B4, B3 vs B5, B4 vs B5) has a bootstrap CI excluding zero either
([[29_results_and_evidence/MATCH_LEVEL_SIGNIFICANCE_N9]]) — the "no overall
gain" verdict below is unchanged and, if anything, reinforced.

## Scope of the claim

"Relations did not help **at this model scale** (~1.5M parameters, ~9.9k
windows)." Not "relations do not help". The data curve was still rising
([[29_results_and_evidence/DATA_EFFICIENCY_STUDY]]), so the variants may not
have had enough data to separate.

## Update 2026-11-03 — Experiment 4: a verified, statistically significant result

**This upgrades the verdict above for the B3-vs-B4 and B4-vs-B5 comparisons
specifically.** `N3_B4_Diagnostics_T4.ipynb` ran a separate, larger,
matched-normalization comparison of B3/B4/B5 across 9 leave-one-match-out
folds (one fold per match, independent of the main 5-fold split). This
session independently downloaded and decoded all 27 raw
`VALIDATE_EXP4_{B3,B4,B5}_matched_fold{0-8}_result.json` files directly from
Drive, verified the arithmetic identity `train_map10 − map_10class ==
train_test_gap` on every one (27/27 pass), and recomputed every statistic
from scratch in a fresh Python process — not taken from any chat-reported
summary.

| Variant | Mean mAP10 (n=9, leave-one-match-out) |
|---|---|
| B5 (graph) | 0.1410 ± 0.0128 |
| B3 (no relations) | 0.1347 ± 0.0090 |
| B4 (flat) | 0.1229 ± 0.0156 |

Paired significance (n=9, independently recomputed, `scipy.stats.ttest_rel` /
`wilcoxon`):

| Pair | t-test p | Wilcoxon p | Significant? |
|---|---|---|---|
| B3 vs B4 | 0.0191 | 0.0195 | **yes** |
| B4 vs B5 | 0.0119 | 0.0078 | **yes** |
| B3 vs B5 | 0.2165 | 0.2031 | no |

**What this does and does not establish:**
- The flat encoder (B4) is now a real, significant regression versus both
  no-relations (B3) and the graph encoder (B5) — a 9-fold, two-test-agreeing
  result, not a single-fold observation. This is the first statistically
  significant pairwise result in the whole B0–B5/diagnostic effort.
- Whether the graph encoder (B5) adds real value over no-relations (B3) at
  all remains **unresolved** — not significant even at n=9. Consistent with,
  but not proof of, B5's separately-documented redundancy with the state
  branch (see the 2026-11-02 clarification below and
  [[32_provenance_and_governance/SUPERVISOR_BRIEF_2026-10-19_INGESTED]]).
- This is a **separate experiment** (the diagnostics notebook's own
  from-scratch pipeline, 9 leave-one-match-out folds) from the main A100
  retrain's own 5-fold checkpoints
  ([[29_results_and_evidence/B2_B5_RETRAIN_2026-11-01]]). It does **not**
  causally explain that retrain's own B4/B5-vs-B3 regression by itself —
  the two results are consistent in direction but were produced by
  different training runs.
- The per-class pattern (DRIVE/TACKLE helped, PASS hurt) from the n=5
  main-protocol result has **not** been recomputed on this n=9 data.
