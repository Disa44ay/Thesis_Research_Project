---
type: protocol
status: as-used
release: "Release 07"
date: "2026-10-01 to 2026-10-03"
evidence: SECONDARY
sources:
  - "Project memory overview.md, 'Official FAANTRA eval-kit feasibility check', 'N3_Train loss-weighting fixes and official scorer', 'Small-dataset claim strengthening'"
  - "claude/HANDOUT_DRAFT_TEXT_2026-10-05.md §7"
related:
  - "[[08_experiments/BENCHMARK_PROTOCOL_LOCK]]"
  - "[[14_decisions/2026-10-01 - Official Scorer As Labelled Reference Only]]"
  - "[[14_decisions/2026-09-24 - D6 Ten Class Primary Nine Class Secondary]]"
  - "[[29_results_and_evidence/RESULTS_INDEX]]"
---

# Evaluation protocol as used

## Task

30 s observation, 5 s anticipation, 5 s stride, 10 classes (the SoccerNet 2026
BAA protocol, [[08_experiments/BENCHMARK_PROTOCOL_LOCK]]). Each query predicts
class, normalised time and actionness.

## Two scorers over the same checkpoints

1. **Main protocol** — the project's own `evaluate()` in `N3_Train.ipynb`:
   per-class average precision from a score-ranked sweep over **all** queries
   (a 0.5 score cut was removed,
   [[30_failures_and_fixes/BUG_AP_SCORE_THRESHOLD]]), averaged into
   **mAP10** (10 classes) and **mAP9** (HEADER excluded). The per-class N4
   file is named for a 3 s tolerance; the full tolerance set of the main metric
   is not restated in any source read here (**Unknown**).
2. **Official FAANTRA-protocol scorer** — the real
   `SoccerNet.Evaluation.ActionSpotting.average_mAP()` (`pip SoccerNet==0.1.62`),
   confirmed by reading github.com/MohamadDalal/FAANTRA directly. Same 10 class
   names (different order, remapped). FAANTRA evaluates at 6.25 Hz; this
   project's grid is 5 Hz, so tolerances were converted through real seconds:
   deltas 5, 10, 15, 20, 25 frames = 1 to 5 s. Reported two ways: fold-mean and
   pooled across folds.

The two scorers do not agree on the ordering of B1/B3/B4/B5. Every claim states
which one it uses ([[31_defensibility_and_positioning/CLAIM_WORDING_RULES]]).

## Reporting rules built into the notebook

- Mean ± std per variant across folds (ddof = 1).
- `paired_compare()`: fold-matched delta, sign count and Wilcoxon signed-rank,
  flagged low-power at n = 5. With 5 folds the smallest two-sided exact p is
  0.0625, so p < 0.05 is impossible.
- Holm correction over the 10 B1–B5 pairs (N4).
- Per-class AP with `n_folds_with_gt`, so thin classes show their reliability.
- HEADER handled two ways at evaluation: mAP10 and mAP9 from the same model.

## Not a head-to-head with FAANTRA

FAANTRA's published numbers come from broadcast video of other matches; this
project uses panoramic SoccerTrack v2 video with game state. Official-protocol
scores are a labelled reference only. See
[[14_decisions/2026-10-01 - Official Scorer As Labelled Reference Only]].
