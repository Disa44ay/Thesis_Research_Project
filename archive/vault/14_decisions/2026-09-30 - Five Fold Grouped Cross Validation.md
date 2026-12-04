---
type: decision
status: decided
date: "2026-09-30"
release: "Release 07"
decided_by: "researcher (final)"
evidence: SECONDARY
sources:
  - "Project memory overview.md, N3 CV decisions"
  - "claude/N3_PREFLIGHT_RESULTS_2026-09-30.md §C"
related:
  - "[[28_model_training/N3_PREFLIGHT]]"
  - "[[29_results_and_evidence/PAIRWISE_SIGNIFICANCE]]"
---

# Decision: 5-fold grouped cross-validation by match

## Decision

5 folds grouped by match on the 9-match set (four folds of 2 test matches, one of 1), greedy assignment.

## Reasoning

Leave-one-out on 9 matches gives single-match test folds, where HEADER (few matches have any) would be noise-dominated. 5 folds keep ~78 % training data (89 % in the 1-match fold) and pool ~2 matches per test fold.

## Alternatives considered

- 9-fold leave-one-match-out — rejected for the thesis; listed as publication-track work.
- 8-fold / 4-fold (old 8-match designs) — superseded by the 9-match set.

## Consequences

- n = 5 paired folds: Wilcoxon minimum p 0.0625, so no comparison can reach p < 0.05. Accepted knowingly; stated in every result.
