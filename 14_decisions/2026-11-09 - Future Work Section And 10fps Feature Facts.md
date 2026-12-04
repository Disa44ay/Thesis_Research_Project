---
type: decision
status: decided
date: "2026-11-09"
decided_by: "researcher (asked for the section), main agent (content)"
evidence: "VERIFIED for the feature-file facts (read directly from the .npz headers and timestamps on 2026-11-09); REPORTED for compute totals (researcher-stated, see COMPUTE_AND_ACCOUNTS)"
sources:
  - "Thesis_Project_v12/artifacts/n2_visual_10fps_full/*.npz (128058_H2, 118575_H1, 117092_H1 headers read)"
  - "Thesis_Project_v12/artifacts/n2_visual_5fps_full/*.npz (128058_H2, 118575_H1 headers read)"
  - "Reports_Docs_Briefs/n2_visual_10fps_full.py (TARGET_FPS = 10, sample_every = round(FPS / TARGET_FPS))"
  - "Thesis_Project_v12/artifacts/diagnostics/n2_5fps_vs_10fps_visual_checks/g5b_temporal_smoothness_all_halves.png"
  - "32_provenance_and_governance/COMPUTE_AND_ACCOUNTS.md (2026-11-02 update)"
  - "32_provenance_and_governance/CLAUDE_SYNC_BACKFILL_2026-10-28.md (10fps extraction on local CPU, 18/18 on 2026-10-28)"
  - "29_results_and_evidence/BACKBONE_CHOICE_PROBE.md (10fps accuracy edge retracted; pooled-AP rule)"
  - "29_results_and_evidence/B2_B5_RETRAIN_2026-11-01.md (5fps grid; B5 redundancy; sequence-length constraint)"
related:
  - "[[14_decisions/2026-11-09 - Results Chapter Structure And Claim Wording]]"
  - "[[14_decisions/2026-09-24 - D4 Ball Track Excluded From Inputs]]"
---

# Decision: Future Work section, and the real rate of the "10 fps" features

## Decision

Chapter 5 (`overleaf_report/chapters/05_conclusion.tex`) gets a "Future Work" section after Limitations, also inserted before Conclusion in `latex/sections/05_discussion_conclusion.tex`. It has:

- A 10-row table of open work: 10 fps training, probes on normalized models, new input for B5, B4 mechanism on 9 folds, equal-input B4/B5 comparison, multiple seeds, pooled-AP backbone/FPS re-check, leak-free ball input, quantitative game-state audit, more data.
- A subsection on the 10 fps features, with a comparison table and the temporal-smoothness figure (copied into `overleaf_report/figures/` and `latex/figures/`).

## New verified fact: the "10 fps" set is 12.5 fps

The video is 25 fps. The extraction script sets `TARGET_FPS = 10` and `sample_every = round(25 / 10)`, which Python rounds to 2, so every 2nd frame is kept. The saved timestamps step by 0.08 s, an effective rate of 12.5 per second. The 5 fps set keeps every 5th frame (0.2 s steps).

| | 5 fps set | "10 fps" set |
|---|---|---|
| sample_every | 5 | 2 |
| Rows, 128058 H2 | 13,550 | 33,875 |
| Rows, 118575 H1 | 14,370 | 35,925 |
| Values per row | 512 (float16) | 512 (float16) |
| File, 128058 H2 | 14.0 MB | 35.0 MB |
| Steps per 30 s window | 150 | 375 |

The vault had no earlier record of the 12.5 rate. Any note that calls this set "10 fps" without qualification is describing the target, not the achieved rate.

## Why it was not used

The fusion layer needs the same number of time steps in every branch, and the state and relation features exist only on the 5 fps grid. Using the 12.5 fps video needs those rebuilt and B2 to B5 retrained, which needed GPU time the project no longer had.

## Claims kept out

- No accuracy gain from 10 fps is claimed; the earlier probe edge was a HEADER artifact and was retracted.
- The about 6 times attention cost is labelled an estimate (2.5 squared), not a measurement.
- The cosine-similarity values in the figure were not available as numbers, so the text describes the figure without quoting values.

## Amendment 2026-11-09 (researcher request)

Chapter 5 now opens with a paragraph explaining what the chapter holds and why, and the sections are reordered: "The 10 fps Video Features" (promoted from a subsection to Section 5.1), then "Future Work", then "Limitations". The same order is used before Conclusion in `latex/sections/05_discussion_conclusion.tex`; the opening paragraph is in the Overleaf file only.
