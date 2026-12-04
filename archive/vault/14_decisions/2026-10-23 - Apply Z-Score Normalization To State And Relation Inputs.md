---
type: decision
status: decided
date: "2026-10-23 (diff written); applied 2026-11-01"
release: "Release 09 (post B2–B5 retrain)"
decided_by: "researcher (confirmed), diff authored by the claude.ai Desktop Project"
evidence: VERIFIED
sources:
  - "claude_sync/NORMALIZATION_FIX_DIFF_2026-10-23.md (Drive, file id 1GWcjapSmUrH6zRHf8j41P4Qzzv_mLNdSFg4EhDzKfNE), read in full 2026-11-01"
related:
  - "[[30_failures_and_fixes/BUG_NO_NORMALIZATION_STATE_RELATION_SCALE]]"
  - "[[29_results_and_evidence/B2_B5_RETRAIN_2026-11-01]]"
  - "[[14_decisions/2026-10-01 - Relation And Velocity Feature Spec]]"
---

# Decision: add real z-score normalization to position/velocity/relation inputs

## Decision

`BAAWindowDataset` applies `(x − mean) / (std + 1e-6)` to position,
velocity, and relation-vector inputs, using real train-only per-fold
stats (`normalization_stats_per_fold.json`), applied after NaN-cleanup
and before padding, with re-masking of padded/invalid slots after
normalization.

## Reasoning

Before this, these channels had no normalization at all —
`norm_stats=None` was the only behavior that existed. Real per-fold stats
show relation-vector means around 26 against state means around 0.2–1.0,
a 25–30x raw-scale gap. An earlier diagnostic
(`N3_FUSION_HYPOTHESIS_RESULTS_2026-10-18.md`) had already found this was
causing scale-dominance in B4's fusion weights (relations=0.719 of
effective contribution, purely from raw-value size, not learned
preference). Re-masking after normalization is required, not defensive:
without it, padded/invalid slots would pick up `-mean/std` instead of
staying zero.

## Alternatives considered

Not independently documented beyond the diff itself — the diff's own
framing treats this as filling a missing step rather than choosing among
alternative normalization schemes.

## Consequences

- Bundled into the same retrain pass as the unified 5fps visual-feature
  re-extraction (one combined pass, not two separable changes) — see
  [[29_results_and_evidence/B2_B5_RETRAIN_2026-11-01]].
- Learned task weights shifted measurably for B2 and B5, barely for B3/B4
  — consistent with an input-scale change, not independently explained
  further.
- B4 and B5 did not improve over B3 after the fix; whether this reflects
  something real about relation-aware modelling or an unrelated
  confound is explicitly **not yet established** — see
  [[14_decisions/2026-11-01 - No Defensible Claim On B4-B5 Relations Regression Yet]].
