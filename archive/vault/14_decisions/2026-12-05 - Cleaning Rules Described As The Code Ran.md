---
type: decision
status: decided
date: "2026-12-05"
decided_by: "researcher (follow the code, chosen in chat), main agent (verification and wording)"
evidence: "code read and run record read on 2026-12-05; the code was not re-run"
sources:
  - "Thesis_Project_v12/code/preprocess_v12.py, lines 57 to 83 and 128 to 145 (not in this repository)"
  - "27_data_pipeline_execution/D9_PREPROCESSING_RUN.md"
  - "10_writing/overleaf_report/chapters/03_methodology.tex, section Cleaning Rules"
related:
  - "[[14_decisions/2026-09-24 - D5 Off-Pitch Rule R4]]"
  - "[[14_decisions/2026-09-24 - D9 Clean Data Before N3]]"
  - "[[27_data_pipeline_execution/D9_PREPROCESSING_RUN]]"
---

# Decision: cleaning rules are described as the code ran them

## Decision

v1.0.0 describes the cleaning rules as `preprocess_v12.py` applied them:

- A cell is masked if it is more than 5 m beyond a pitch line.
- A cell is also masked if it is outside the pitch by more than one grid cell while its team has more than 11 players present.
- A cell is also masked if the slot moves faster than 12 m/s over 25 frames. This flags nothing in the current data.
- A frame is flagged if a team is left with 8 or fewer players, or fewer than 20 remain in total.
- A window is dropped if a frame it observes is flagged. 9,972 windows became 9,928.

## Why

The report says a cell is masked if its team has more than 11 players, and that frames containing masked cells are flagged. The run masked 19,345 cells and flagged 393 frames, and the code matches those rules above.

## Updated

README, and the same sentence in `10_writing/thesis_reader.html`, `10_writing/latex/sections/03_methodology.tex`, `11_publication/conference_paper.tex` and the `12_defense/` scripts, slides and simulator. The LaTeX files were not compiled.

## Left unchanged

- The thesis report in `10_writing/overleaf_report/`. It still has the old wording. Correcting it was not decided.
- [[14_decisions/2026-09-24 - D5 Off-Pitch Rule R4]] and [[14_decisions/2026-12-05 - Current Title And Unsupported Claims Fixed In Drafts And v0.11.4]], dated records that use the shorter wording.
