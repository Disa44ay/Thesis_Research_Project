---
type: experiment-record
status: complete-timing-only
release: "Release 07"
date: 2026-09-25
evidence: SECONDARY
sources:
  - "Project memory areas/v12_track.md, 'N3 pilot (timing only)'"
  - "claude/SESSION_HANDOFF_QA_2026-09-30.md, 'N3 status'"
related:
  - "[[28_model_training/MODEL_TRAINING_INDEX]]"
  - "[[25_gate_validation/GATE_H_COMPUTE_FEASIBILITY_RESULTS]]"
  - "[[14_decisions/2026-10-01 - Keep Model Capacity Small]]"
---

# N3 timing pilot (B1, one fold) — cost only, not a result

## Purpose

Measure wall-clock and GPU cost before spending scarce credits. It answers
"can this be afforded", not "does fusion help". It produced **no loss, accuracy
or mAP number**.

## Setup

- B1 (visual-only): 4-layer Transformer temporal encoder + fixed-query
  Transformer decoder (12 queries = train-fold max `baa_action_count` + 5),
  actionness / class / time heads, Hungarian matching. Reported at the time as
  "5.4M parameters"; the trained B1 has 1,410,191 — see
  [[30_failures_and_fixes/BUG_DOCUMENTATION_STATUS_DRIFT]].
- One fold: test 117092, train the other 7 usable matches (old 8-match set,
  raw non-preprocessed v1.2 windows).
- A100-SXM4-80GB on a borrowed Colab Pro account (not the researcher's own).

## Two runs

1. 50 steps: 0.076 s/step, 301.6 MB peak VRAM. The compute-unit reading
   (0.75 CU over ~9 min) included idle connection time — not trusted.
2. Clean re-run, one uninterrupted cell, 3 epochs × 490 steps + one eval:
   epochs 25.8 / 25.8 / 26.0 s, eval 0.8 s, cell 78.4 s, 301.6 MB peak.
   CU 146.28 → 145.93 = 0.35 CU, i.e. **~16 CU/hour**, normal A100 pricing.

Derived: ~0.116 CU/epoch (7-match train fold, 7,825 windows), ~0.0036 CU per
eval pass (1,065 windows). Idle connection costs ~5 CU/hour on top.

## What it changed

- 301.6 MB of 80 GB showed compute was never the constraint; data was.
  This fed [[14_decisions/2026-10-01 - Keep Model Capacity Small]].
- The cost table was redone for the final 9-match, 5-fold design in
  [[28_model_training/N3_PREFLIGHT]].

## Stale aspects

8-match fold sizes, raw (pre-D9) windows. Do not cite its fold-cost
projections (8-fold ~18.5 CU, 4-fold ~7.9 CU at 20 epochs) as current.
