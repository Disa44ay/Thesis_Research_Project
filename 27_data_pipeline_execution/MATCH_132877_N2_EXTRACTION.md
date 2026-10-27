---
type: execution-record
status: complete
release: "Release 07"
date: 2026-09-30
evidence: SECONDARY
sources:
  - "claude/SESSION_SUMMARY_HELD_MATCH_AND_N2_V12_2026-09-29.md §2, §5, §6"
  - "claude/n2_v12.py (Project copy)"
related:
  - "[[14_decisions/2026-09-29 - Held Matches Option B]]"
  - "[[27_data_pipeline_execution/N2_FEATURE_REUSE_CHECK]]"
  - "[[30_failures_and_fixes/BUG_N2_V12_MISSING_PROBES_AND_LOCK]]"
---

# N2 extraction and row-alignment check for match 132877

## Context

132877 was held on both tracks, so no v1.0 features exist for it. Releasing it
([[14_decisions/2026-09-29 - Held Matches Option B]]) required new GPU work —
the only GPU work the release decision caused.

## Implementation

`n2_v12.py` ports the pure-computation functions from `common.py` 0.4.0
(`visual_preprocess_frame`, `load_visual_backbone`,
`extract_visual_features_half`, then `ffprobe_video` and `decoded_frame_pts`)
with the locked `VISUAL_*` constants. It deliberately does **not** port v1.0's
`fetch()`: videos come through `common_v12.fetch_verified()` so the pinned
release check is not bypassed. Notebook `N2_v12_132877_extract.ipynb`.

Three gaps were hit on the first real run and fixed at the source
([[30_failures_and_fixes/BUG_N2_V12_MISSING_PROBES_AND_LOCK]]).

## Result (executed notebook output)

| Half | decoded | sample every | rows | shape | first_pts |
|---|---|---|---|---|---|
| H1 | 67,700 | 5 | 13,540 | (13540, 512) float16 | 1.0 |
| H2 | 69,350 | 5 | 13,870 | (13870, 512) float16 | 1.0 |

13,540 × 5 = 67,700 and 13,870 × 5 = 69,350 exactly; no short decode.
`first_pts = 1.0` matches Gate E's recorded entries for 132877.

## Row-alignment validation (separate CPU session, same Part III method)

| Check | H1 | H2 |
|---|---|---|
| shape, dtype | PASS | PASS |
| all finite | PASS | PASS |
| index grid (row j → 0.2 j s) | max dev 4.5e-13 s | max dev 4.5e-13 s |
| window coverage | 535 windows, obs [0, 67500], covered to 67695 | 548 windows, obs [0, 69125], covered to 69345 |
| windows on 5-frame grid | PASS | PASS |

Saved as `artifacts/diagnostics/132877_n2_row_alignment_validation`.

## Permanent limit

132877 will never have a v1.0 reference array to cross-check against.
