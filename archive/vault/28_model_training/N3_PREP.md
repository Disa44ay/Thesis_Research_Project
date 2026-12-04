---
type: execution-record
status: complete
release: "Release 07"
date: 2026-10-01
evidence: SECONDARY
sources:
  - "Project memory areas/v12_track.md, 'N3_Prep.ipynb'"
  - "Project memory overview.md, 'N3 feature-engineering specs'"
related:
  - "[[14_decisions/2026-10-01 - Relation And Velocity Feature Spec]]"
  - "[[28_model_training/N3_PREFLIGHT]]"
  - "[[29_results_and_evidence/GSR_ZERO_OFFSET_PIXEL_CHECK]]"
---

# N3_Prep — derived game state and relation features

## Context

CPU notebook between the locked pre-flight outputs and GPU training. Builds
the per-half arrays that B2–B5 read. Ran end to end on real data, 2026-10-01;
every cell's assert passed.

## Checks that passed

- 9,928 `keep_clean` windows; 132831 absent; class-index mapping consistent.
- Class weights and fold assignment re-derived independently and identical to
  the pre-flight values (two notebooks, same numbers).
- Real per-half slot counts: 117092 23/33, 117093 23/27, 118575 22/29,
  118576 23/28, 118577 24/30, 118578 22/30, 128057 23/23, 128058 23/32,
  132877 22/35. **132877 H2 = 35 is the global maximum (S_MAX).**

## Timestamp-grid check (added after the researcher asked for the offset to be justified)

12 of 18 halves have stored feature timestamps that deviate from 0.2 j (the
1.000 s-start halves). The notebook always uses 0.2 j; the check confirms this
is correct.

The GSR sampling index `idx = 5 × j` (zero offset) rests on composing two
validated facts — the N2 row rule and follow-up E (GSR index tracks video
index). It was **not** pixel-verified here; that check came later
([[29_results_and_evidence/GSR_ZERO_OFFSET_PIXEL_CHECK]]).

## Outputs (`Thesis_Project_v12/artifacts/n3_prep/`)

- `derived_state/` per half: positions, velocity, presence_mask, role_code,
  team_code, player_ids, B4 relation vector, pair_valid mask.
- `class_weights.json`, `fold_{0..4}_ids.json`.
- Tables `n3_prep_windows`, `n3_prep_fold_summary`, `n3_prep_derived_summary`.

Drive inventory note: all five `fold_N_ids.json` files are exactly 218,661
bytes. Not hash-checked; **Requires confirmation** that they differ in content.

## Feature specs used

Velocity reuses the D9 lag (25 frames); B4 pads to S_MAX = 35 slots → 595
pairs × 3 scalars = 1,785 dims with a validity mask; B5 uses native variable
slots. Full reasoning:
[[14_decisions/2026-10-01 - Relation And Velocity Feature Spec]].

## Known gap

Absent-player slots in the raw positions/velocity arrays were stored as NaN.
Only the B4 relation vector had been zeroed. This caused the B2/B3 crash in
training ([[30_failures_and_fixes/BUG_NAN_LEAK_STATE_INPUTS]]).
