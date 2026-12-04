---
type: experiment-record
status: supportive-not-proof
release: "Release 08 (post-reconciliation)"
date: 2026-10-18
evidence: VERIFIED
sources:
  - "Drive artifacts/n3_train/error_analysis/error_breakdown_summary_adaptive_threshold.csv (file id 1Hjn5fzehwF_vyvNEoHTKQy2dLOBbza0u), read 2026-10-28"
  - "Drive artifacts/n3_train/error_analysis/score_distribution.csv (file id 1AGgC-ky9qDjGOAWPqlmjdBJAAfE31yOd), read 2026-10-28"
  - "Drive artifacts/n3_train/fusion_hypothesis_tests/gt_adjacency_rates.csv (file id 13Q7pmJLGyflN44FjiBNGv-MDDFUxuxOx), read 2026-10-28"
related:
  - "[[29_results_and_evidence/PER_CLASS_AND_FOLD_DIAGNOSTICS]]"
  - "[[29_results_and_evidence/CAUSAL_ABLATION_PROBES]]"
---

# Error taxonomy for PASS and DRIVE (the two classes with enough events to analyse)

Discovered during a Drive inventory pass (folder `error_analysis`, run
2026-10-18, not captured in any processed chat log). Brought in per explicit
user instruction. Every other class has too few real events per fold (3–221)
for the breakdown below to be meaningful; PASS (n = 8,097 pooled) and DRIVE
(n = 7,208 pooled) are the only two with enough volume.

## Method

A per-prediction error taxonomy at an adaptive confidence threshold (not the
mAP10 ranking metric used elsewhere in this vault — this is a hit/miss/false-
positive breakdown at a chosen operating point, a different and complementary
lens, not a replacement for the AP numbers in
[[29_results_and_evidence/B0_B5_MAIN_PROTOCOL_RESULTS]]). Each real event is
one of: `tp` (correctly detected and classified), `class_confusion_miss`
(detected but assigned the wrong class), `time_miss` (right class, wrong
time), or `fully_missed` (not detected at all). Each predicted positive that
isn't a true positive is `class_confusion_fp` or `spurious_fp`.

## Pooled across 5 folds (10-class main protocol, adaptive threshold)

| Variant | DRIVE: TP rate | PASS: TP rate | PASS: class-confusion-miss rate |
|---|---|---|---|
| B1 | 82.5% | 20.6% | 63.4% |
| B2 | 85.2% | 20.8% | 65.8% |
| B3 | 82.2% | 23.6% | 60.2% |
| B4 | 84.9% | 17.8% | 69.4% |
| B5 | 82.2% | 22.6% | 60.3% |

**Re-derived independently 2026-10-28** from the raw per-fold-per-class CSV
(summed across folds, divided by pooled `n_real_events`).

## Reading

- **DRIVE is detected correctly 82–85% of the time across every variant** —
  high and flat, consistent with DRIVE's high AP in the main protocol tables.
- **PASS is correctly detected only 18–24% of the time**, and **60–69% of its
  errors are class confusions, not missed detections** — the model usually
  finds *something* at the right place/time for a PASS event, but labels it
  as a different class. This is a different failure mode from "the model
  can't see PASS events" and should inform any future architecture or
  threshold work, but it does not change this vault's RQ1/RQ2 verdicts,
  which are about mAP10 ranking, not this fixed-threshold taxonomy.
- The `score_distribution.csv` companion file (max/p99/p95/median predicted
  score and fraction of predictions above 0.5, per variant/fold) was read but
  not deeply analysed here; most fold/variant combinations have 0 predictions
  above 0.5 (median raw scores are 0.06–0.10), confirming all models operate
  at a low raw-score regime at this adaptive threshold — consistent with the
  class-confusion-heavy PASS picture above rather than a separate finding.

## Why PASS/DRIVE confusion is plausible: ground-truth temporal adjacency

`gt_adjacency_rates.csv` (Drive `fusion_hypothesis_tests/`, file id
`13Q7pmJLGyflN44FjiBNGv-MDDFUxuxOx`, read 2026-10-28) measures, in the
**ground truth itself**, how often one class's event is followed by another
class's event within 1/2/3 seconds. PASS→DRIVE adjacency is 23.1% within 1s,
63.8% within 2s, 75.9% within 3s; DRIVE→PASS is 25.1% / 68.2% / 79.2%. These
two classes are extremely likely to appear right next to each other in the
real sequence of play (a pass is usually followed by a drive, or vice versa).
This is dataset structure, not a model property, but it is a plausible
contributor to why class confusion (not missed detection) dominates PASS's
errors above — not independently proven to be the cause.

## Scope

This is a secondary diagnostic at one fixed operating point, not re-verified
against a tracker-reported aggregate (none was found), and does not supersede
or contradict any mAP10-based result elsewhere in this vault.

## Decisions that cite this note

- [[14_decisions/2026-11-09 - Results Chapter Structure And Claim Wording]]
