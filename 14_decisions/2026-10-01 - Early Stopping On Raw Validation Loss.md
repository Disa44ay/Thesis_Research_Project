---
type: decision
status: decided
date: "2026-10-01 (early stopping); 2026-10-02 (raw loss criterion)"
release: "Release 07"
decided_by: "researcher (locked); criterion fixed after a real run"
evidence: SECONDARY
sources:
  - "Project memory overview.md, N3 build strategy (3) and 'Uncertainty-weighted loss unbounded below'"
related:
  - "[[30_failures_and_fixes/BUG_UNCERTAINTY_LOSS_UNBOUNDED]]"
  - "[[28_model_training/TRAINING_INFRASTRUCTURE]]"
---

# Decision: Early stopping, selected on raw validation loss

## Decision

Stop when validation loss stops improving for N epochs, instead of a fixed 10/20/30-epoch count; select on the raw (unweighted) validation loss.

## Reasoning

Protects small folds from overfitting and caps GPU spend per fold. The weighted (uncertainty) loss is unbounded below, so it cannot be the stopping signal.

## Alternatives considered

- Fixed epoch count — rejected (a guess).
- Stop on weighted loss — rejected after B1 fold 0 went negative.

## Consequences

- Convergence varied 8 to 28 epochs per fold.
