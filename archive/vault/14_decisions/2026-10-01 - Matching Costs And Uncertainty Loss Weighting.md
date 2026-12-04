---
type: decision
status: decided
date: "2026-10-01"
release: "Release 07"
decided_by: "researcher (asked for no-guesswork choices)"
evidence: SECONDARY
sources:
  - "Project memory overview.md, 'N3_Train loss-weighting fixes and official scorer'"
related:
  - "[[28_model_training/TRAINING_INFRASTRUCTURE]]"
  - "[[30_failures_and_fixes/BUG_UNCERTAINTY_LOSS_UNBOUNDED]]"
---

# Decision: Equal Hungarian costs and learned uncertainty loss weights

## Decision

Hungarian cost weights 1.0 / 1.0 (class probability, normalised time difference). Loss terms combined with learned homoscedastic uncertainty weights (Kendall, Gal & Cipolla 2018) instead of fixed lambdas.

## Reasoning

The earlier 1.0 / 5.0 had no justification; both cost terms are already on [0, 1]. Learned weights add 3 scalars, cost nothing extra and cite a standard method instead of hand-picked numbers.

## Alternatives considered

- Hand-tuned lambdas — rejected (guesswork, rerun risk).

## Consequences

- Required the raw-loss stopping criterion.
