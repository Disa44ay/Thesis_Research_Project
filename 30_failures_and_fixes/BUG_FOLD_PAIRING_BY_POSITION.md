---
type: failure
status: fixed
release: "Release 07"
date: 2026-10-02
evidence: SECONDARY
sources:
  - "Project memory overview.md, 'Robustness + Drive backup infrastructure'"
related:
  - "[[29_results_and_evidence/PAIRWISE_SIGNIFICANCE]]"
---

# Paired comparisons matched folds by list position

- **Risk:** `paired_compare()` paired variant A's fold k with variant B's fold k
  by list index. After a partial failure (a missing fold), two variants'
  comparisons would silently misalign.
- **Fix:** pair by explicit fold id, with a loud warning if a fold is missing on
  one side.
- **Impact:** surfaced while adding crash isolation; fixed before the final
  significance tests. All 30 result files exist, so the final tests pair all
  five folds.
