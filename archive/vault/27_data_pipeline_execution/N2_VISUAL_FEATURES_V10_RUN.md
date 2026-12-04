---
type: execution-record
status: complete-reused-in-v12
release: "Release 07"
date: 2026-09-23
evidence: SECONDARY
sources:
  - "Project memory areas/n2_notebook.md (2026-09-23/24)"
related:
  - "[[27_data_pipeline_execution/DATA_PIPELINE_INDEX]]"
  - "[[14_decisions/2026-09-22 - N2 Visual Feature Spec Locked]]"
  - "[[27_data_pipeline_execution/N2_FEATURE_REUSE_CHECK]]"
  - "[[20_system_architecture/VISUAL_FEATURE_EXTRACTION_PIPELINE]]"
---

# N2 — Visual Features, first real run (v1.0 data)

## Context

The only GPU stage of the pipeline (Gate H measured GPU at 0.34 % of
per-match time, [[25_gate_validation/GATE_H_COMPUTE_FEASIBILITY_RESULTS]]).
Ran on an A100-SXM4-40GB Colab runtime, `common.py` v0.4.0
(sha256 prefix `aa3b2a99d872`). Completed 2026-09-23.

## Implementation

- Spec locked before the run: **5 FPS grid, frozen ResNet-18, 512-dim,
  FP16 storage** — reasons in
  [[14_decisions/2026-09-22 - N2 Visual Feature Spec Locked]].
- One continuous decode-and-sample pass per usable half, one
  `(n_grid_frames, 512)` array per half — not per window, because windows
  overlap ~83 % (5 s stride, 30 s window) and per-window extraction would
  decode the same frames repeatedly.
- 5 cells: mount + GPU check, backbone load with a dummy batch (output
  `(2, 512)`, ~45 MB GPU memory), rebuild the usable-halves list from N1 and
  cross-check it against N1's GSR checkpoint (16/16), a dry run on
  117093 H1, then the checkpointed loop.
- From this notebook on, generated cells follow one format: a one-sentence
  markdown cell, then a code cell with no comments.

## Result

Checkpoint `{'OK': 16}`. Output `visual_features/<match>_H<half>.npz`
(features float16, timestamps float64) at `Thesis_Project/artifacts/n2/`.

| Half | rows | Half | rows |
|---|---|---|---|
| 117092 H1 | 13475 | 118577 H1 | 14485 |
| 117092 H2 | 13510 | 118577 H2 | 14495 |
| 117093 H1 | 13525 | 118578 H1 | 14070 |
| 117093 H2 | 14095 | 118578 H2 | 14195 |
| 118575 H1 | 14370 | 128057 H1 | 13525 |
| 118575 H2 | 14685 | 128057 H2 | 14070 |
| 118576 H1 | 14565 | 128058 H1 | 13795 |
| 118576 H2 | 14555 | 128058 H2 | 13550 |

## Observations

- 14 of 16 halves logged `short_decode` (a few dozen to ~275 frames short of
  the GSR-derived target). This is the known GSR-vs-video frame-count gap from
  Gate E, not a new defect (e.g. 117093 H1 decoded 67,625, equal to N1's own
  `video_frames_derived`).
- Drive downloads failed per file (`FileURLRetrievalError`, Drive quota); the
  Hugging Face fallback worked every time.
- The loop was interrupted and resumed in at least two sessions; the
  checkpoint skipped finished halves with no duplicate work.

## What happened next

The v1.2 release kept the 30 `.mp4` files byte-identical, so these features
were **reused by row index** on the v1.2 track
([[27_data_pipeline_execution/N2_FEATURE_REUSE_CHECK]]). Only 132877 needed new
extraction ([[27_data_pipeline_execution/MATCH_132877_N2_EXTRACTION]]).

## Account note

N1 and N2 ran on one Google/Colab account. Later stages used other accounts
(see [[32_provenance_and_governance/COMPUTE_AND_ACCOUNTS]]).
