# Data audit and cleaning

[Roadmap](../README.md) | [Previous: Feasibility](02-feasibility.md) | [Next: Inputs and folds](04-inputs-and-folds.md)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/diagrams/audit-dark.svg">
  <img alt="Flowchart of matches and windows removed by the audit" src="../assets/diagrams/audit.svg">
</picture>

## The dataset changed under us

- Release v1.2 changed what a frame index means.
- [A separate v1.2 track](../archive/vault/14_decisions/2026-09-24%20-%20D1%20Separate%20v1.2%20Track.md), with the v1.0 work left untouched for comparison.
- [Annotation frame k is video frame k](../archive/vault/14_decisions/2026-09-24%20-%20D2%20Adopt%20v1.2%20Clock.md). Direct evidence covers two halves, plus the release notes.
- [Video features reused by row index](../archive/vault/14_decisions/2026-09-24%20-%20D3%20Reuse%20N2%20Features%20By%20Row%20Index.md) for 8 matches. The video files were byte-identical.
- All trained results come from the v1.2 track.

## What we found, and what we did

| Problem | Evidence | Handling |
|---|---|---|
| Video start offset | About 1 s in 14 of 20 halves | Handled per half |
| Missing tail video | About 10 s in 10 of 20 halves | Windows follow the decoded video |
| Calibration defect, match 132831 | Two keypoints swapped, documented by the dataset maintainers | [Excluded](../archive/vault/14_decisions/2026-09-29%20-%20Held%20Matches%20Option%20B.md) |
| Ball track | Interpolated between events, so it points at the next one | [Never a model input](../archive/vault/14_decisions/2026-09-24%20-%20D4%20Ball%20Track%20Excluded%20From%20Inputs.md) |
| Players far off the pitch | Cells just outside the lines are real players, so only extreme ones are treated | [Masked by rule](../archive/vault/14_decisions/2026-09-24%20-%20D5%20Off-Pitch%20Rule%20R4.md) |
| Boxes from the new `mot/` folder | Same detections the game state was built from | [Not used](../archive/vault/14_decisions/2026-09-23%20-%20MOT%20Boxes%20Not%20Used%20As%20Input.md) |

Source: [report table `tab:audit`](../archive/vault/10_writing/overleaf_report/chapters/03_methodology.tex).

## One decision we reversed

- Match 132877 was [quarantined](../archive/vault/14_decisions/2026-09-22%20-%20Match%20132877%20Quarantined%20In%20N1.md) on the old release.
- On v1.2 it failed one test, and an accepted control match failed the same test by almost the same margin.
- So it was [released](../archive/vault/14_decisions/2026-09-29%20-%20Held%20Matches%20Option%20B.md). The corrected test was written after seeing the result, and is labelled that way.
- A 12-frame residual in one half is still unexplained.
- Match 132831 stayed out: 402 of 439 speeds above 12 m/s, which no usable half had.

## Cleaning

- [Flag and mask before training](../archive/vault/14_decisions/2026-09-24%20-%20D9%20Clean%20Data%20Before%20N3.md). Frames are never deleted, because that would shift the video index.
- A cell is masked if it is more than 5 m past a line, or outside the pitch by more than one grid cell while its team shows more than 11 players.
- A frame is flagged if a team is left with 8 or fewer players, or fewer than 20 remain.
- 9,972 windows became 9,928.
- These bullets [follow the code](../archive/vault/14_decisions/2026-12-05%20-%20Cleaning%20Rules%20Described%20As%20The%20Code%20Ran.md), [preprocess_v12.py](../code/pipeline/preprocess_v12.py). The thesis report words the rules differently.

Alignment limit: a box-sharpness check on two halves peaks at zero shift, but two night halves still look misaligned.

## What broke

| Failure | Effect on results |
|---|---|
| [Two weak checks: a wrong coordinate origin, and a test that could not fail](../archive/vault/30_failures_and_fixes/BUG_EARLY_CHECKS_FALSE_ALARMS.md) | None |
| [A pre-set rule also failed an accepted control](../archive/vault/30_failures_and_fixes/BUG_HELD_TEST_T4B_RULE.md) | Post hoc correction, disclosed |
| [The pixel check ignored the 1 s start](../archive/vault/30_failures_and_fixes/BUG_GSR_CHECK_SEEK_ANCHOR.md) | First run thrown away |
| [One duplicate event counted twice](../archive/vault/30_failures_and_fixes/BUG_BAS_CENSUS_DUPLICATE.md) | Caught before training |
| [Four bugs in the first acquisition build](../archive/vault/30_failures_and_fixes/BUG_N1_COMMON_PY_FIXES.md) | None |
| [A `gdown` update broke the file listing](../archive/vault/30_failures_and_fixes/BUG_GDOWN_JSON_LISTING.md) | None |
| [A figure crashed on a shape mismatch](../archive/vault/30_failures_and_fixes/BUG_FIG_CLASS_CENSUS_SHAPE.md) | None |

## Code

- [N1_v12_acquire_validate](../notebooks/1_acquisition_and_audit/N1_v12_acquire_validate.ipynb) and [N1_N2_v12_independent_checks](../notebooks/1_acquisition_and_audit/N1_N2_v12_independent_checks.ipynb)
- [V12_followup_checks](../notebooks/1_acquisition_and_audit/V12_followup_checks.ipynb), [DIAG_quarantine_feasibility](../notebooks/1_acquisition_and_audit/DIAG_quarantine_feasibility.ipynb)
- [V12_N1c_v2_decision_preprocess_and_visualize](../notebooks/1_acquisition_and_audit/V12_N1c_v2_decision_preprocess_and_visualize.ipynb)
- [04_gsr_offset_extended_verification](../notebooks/1_acquisition_and_audit/04_gsr_offset_extended_verification.ipynb), [Gsr_box_spatial_audit_v2](../notebooks/1_acquisition_and_audit/Gsr_box_spatial_audit_v2.ipynb)
- [common_v12.py](../code/pipeline/common_v12.py), [followup_b_v12.py](../code/pipeline/followup_b_v12.py), [followup_c_v12.py](../code/pipeline/followup_c_v12.py), [followup_d_v12.py](../code/pipeline/followup_d_v12.py)

---

[Roadmap](../README.md) | [Previous: Feasibility](02-feasibility.md) | [Next: Inputs and folds](04-inputs-and-folds.md)
