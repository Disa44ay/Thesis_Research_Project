---
type: experiment-record
status: supportive-not-proof
release: "Release 08 (post-reconciliation)"
date: 2026-10-19
evidence: VERIFIED
sources:
  - "Drive artifacts/n3_train/fusion_hypothesis_tests/train_test_gap.csv (file id 1vB0YqonMfZgrV6yOF6OQccYwd9Wt--wl), read 2026-10-28"
related:
  - "[[29_results_and_evidence/B0_B5_MAIN_PROTOCOL_RESULTS]]"
  - "[[29_results_and_evidence/MATCH_LEVEL_SIGNIFICANCE_N9]]"
---

# Train/test generalization gap (B3, B4, B5)

Discovered during a Drive inventory pass (folder `fusion_hypothesis_tests`,
run 2026-10-19, not captured in any processed chat log). Brought in per
explicit user instruction, as a validity check for the main B0–B5 comparison:
is the model memorizing training matches, which would inflate or distort the
headline numbers?

## Train vs. test mAP10, per fold, B3/B4/B5

| Variant | fold 0 | fold 1 | fold 2 | fold 3 | fold 4 |
|---|---|---|---|---|---|
| B3 gap (train − test) | +0.0005 | +0.0004 | −0.0084 | −0.0006 | −0.0127 |
| B4 gap (train − test) | −0.0016 | +0.0026 | −0.0134 | +0.0064 | −0.0063 |
| B5 gap (train − test) | +0.0011 | +0.0014 | −0.0088 | +0.0040 | −0.0070 |

**Re-derived independently 2026-10-28** from the raw per-fold CSV: all 15
gaps are within ±0.013 mAP10, small relative to the ~0.06 spread between the
statistical floor (B0) and the informed variants. Several folds show test
mAP10 *above* train mAP10 (negative gap) — the model is not overfitting the
training matches.

## Reading

This is a sanity/validity check, not a new result: it supports treating the
B0–B5 comparisons in
[[29_results_and_evidence/B0_B5_MAIN_PROTOCOL_RESULTS]] as a fair
generalization comparison rather than one contaminated by training-set
memorization. It does not test for match-level leakage between folds (that
is handled by the grouped-by-match fold assignment documented elsewhere in
this vault) — it only compares a trained model's own train-split score to
its held-out test-split score.
