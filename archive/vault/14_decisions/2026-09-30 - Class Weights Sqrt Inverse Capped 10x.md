---
type: decision
status: decided
date: "2026-09-30"
release: "Release 07"
decided_by: "researcher (final)"
evidence: SECONDARY
sources:
  - "Project memory overview.md, weight-ratio cap"
  - "claude/N3_PREFLIGHT_RESULTS_2026-09-30.md §B"
related:
  - "[[28_model_training/N3_PREFLIGHT]]"
  - "[[14_decisions/2026-09-24 - D6 Ten Class Primary Nine Class Secondary]]"
---

# Decision: Class-weighted loss: sqrt-inverse-frequency, capped at 10x

## Decision

sqrt-inverse-frequency weights normalised to a weighted mean of 1.0, capped at 10x. HEADER weight 6.386689.

## Reasoning

Near-zero cost; cites SoccerNet 2026 rare-class practice. Of the caps shown (10x, 12.5x, 15x — HEADER 6.385 / 7.963 / 9.533), 10x was chosen: no GPU cost difference, but higher caps raise the chance of a loss spike on 27 examples, which would force a rerun on a borrowed A100; more weight does not add information at n = 27 and mostly raises memorisation; instability on HEADER could hurt the shared encoder for PASS/DRIVE, which the main comparison rests on.

## Alternatives considered

- Full inverse frequency (ratio 304.9x) — overcorrects.
- Uncapped sqrt (17.5x) — riskier.
- Only the 9-class fallback — kept as mAP9, not as the sole handling.

## Consequences

- Weight tensor locked and re-derived identically in N3_Prep.
- An earlier uncapped HEADER figure (10.99 vs 11.073) is unexplained.
