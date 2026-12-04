---
type: failure
status: fixed
release: "Release 09 (post B2–B5 retrain)"
date: "2026-10-23 (diff written), applied 2026-11-01"
evidence: VERIFIED
sources:
  - "claude_sync/NORMALIZATION_FIX_DIFF_2026-10-23.md (Drive, file id 1GWcjapSmUrH6zRHf8j41P4Qzzv_mLNdSFg4EhDzKfNE), read in full 2026-11-01"
  - "b2b5_retrain_task_weights.csv (Drive, file id 1npzVmmpTzMYCnpNW83Q1bz6K1anm1RWV), read 2026-11-01"
related:
  - "[[29_results_and_evidence/B2_B5_RETRAIN_2026-11-01]]"
  - "[[14_decisions/2026-10-23 - Apply Z-Score Normalization To State And Relation Inputs]]"
  - "[[30_failures_and_fixes/FAILURES_INDEX]]"
---

# State and relation inputs had no normalization at all

- **Symptom:** `B4`'s effective fusion-branch contribution (fuse-weight
  share × real output std, normalized to sum to 1) was relations=0.719 /
  state=0.221 / visual=0.060 — one branch dominating almost completely,
  flagged by an earlier diagnostic
  (`N3_FUSION_HYPOTHESIS_RESULTS_2026-10-18.md`, not in this vault) as
  "scale-dominance, not learned preference."
- **Root cause:** `BAAWindowDataset.__getitem__` passed position, velocity,
  and relation-vector inputs straight through with `norm_stats=None` — not
  incorrect code, a normalization step that simply did not exist yet. Real
  per-fold stats show why this mattered: relation-vector means sit around
  26 while state (position/velocity) means sit around 0.2–1.0 — a 25–30x
  raw-scale gap. Fed unnormalized into a fusion model, the larger-scale
  branch dominates the fusion weights regardless of which branch actually
  carries more predictive signal.
- **Fix:** real z-score normalization, `(x − mean) / (std + 1e-6)`, using
  real train-only per-fold stats (`normalization_stats_per_fold.json`),
  applied after NaN-cleanup and before padding, with re-masking after
  normalization (required, not defensive — padded/invalid slots would
  otherwise become `-mean/std` instead of staying zero).
- **Applied:** in the 2026-11-01 B2–B5 Colab Pro A100 retrain, bundled with
  the unified 5fps visual-feature re-extraction into the same pass. See
  [[29_results_and_evidence/B2_B5_RETRAIN_2026-11-01]] for the outcome.
- **Impact — confirmed, not yet fully explained:** learned task weights
  shifted measurably old→new (B2 mean actionness weight 0.9235→0.8373, B5
  0.9976→0.8079; B3/B4 barely moved, 0.8452→0.8480 and 0.6916→0.6753 —
  independently re-verified against the raw CSV). B2's mean mAP10 rose
  (+0.0102 vs. the original main-protocol run); B4/B5 showed a small
  regression against B3 that is under active diagnosis, not yet explained
  by a tested mechanism — see
  [[29_results_and_evidence/B2_B5_RETRAIN_2026-11-01]]'s "no defensible
  claim yet" section. **Do not read this fix as "proven to help" or
  "proven to hurt" — only as a real, confirmed input-pipeline change with
  a correlated, not yet mechanism-tested, outcome.**
