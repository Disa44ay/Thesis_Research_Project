---
type: failure
status: fixed
release: "Release 07"
date: 2026-10-02
evidence: SECONDARY
sources:
  - "Project memory overview.md, 'CRITICAL real bug caught ... wrong time-target field' and 'Time-key fix ... confirmed'"
related:
  - "[[28_model_training/TRAINING_INFRASTRUCTURE]]"
  - "[[30_failures_and_fixes/FAILURES_INDEX]]"
---

# Wrong time-target field (`position_ms` instead of `normalized_time`)

- **Symptom:** after B0 "succeeded" (mAP10 ~0.06–0.07), the printed sanity
  check `reference_ms − observation_end_time_ms`, which should be ~0, read in
  the millions.
- **Root cause:** `TARGET_TIME_KEY` candidate list never included the
  pre-computed `normalized_time` / `time_to_action_ms` fields, so it resolved
  to `position_ms`, an absolute match-clock time. The dataset then clamped
  `(t − ref) / 5000` to [0, 1], collapsing most targets to exactly 0.0 or 1.0
  with no error. Sample check: `time_to_action_ms` 1880 / 5000 = 0.376 =
  `normalized_time` exactly.
- **Blast radius:** the time-regression target of every variant; B0's class
  mean times and ground-truth eval times too. The first B0 numbers were wrong.
- **Fix:** key resolution ranks `normalized_time`, then relative `*_ms` fields
  (÷ 5000), with `position_ms` last. One shared `raw_norm_time()` used
  everywhere. A hard, unclamped check asserts > 95 % of 2,000 sampled events in
  [0, 1]. Every result is tagged with its key/mode; stale-tagged results are
  retrained automatically.
- **Confirmed:** real rerun resolved `normalized_time`, 100.00 % of 4,952
  events in [0, 1]; all 5 old B0 files were detected as stale and retrained.
  B0 stayed in the same range (0.061–0.072), which is expected for a floor
  driven by class frequency, not proof of a remaining bug.

**Lesson:** plausible-looking non-zero scores are not evidence the pipeline is
correct. A wrong but consistent target still trains.
