---
type: decision
status: decided
date: "2026-11-09"
decided_by: "researcher (chose local TeX install), main agent (implementation)"
evidence: VERIFIED
sources:
  - "Local Tectonic 0.17.0 build of overleaf_report, 2026-11-09: 77 pages, exit 0, no undefined references or citations"
related:
  - "[[14_decisions/2026-11-07 - Central Format Lock For Report Sections]]"
  - "[[14_decisions/2026-11-09 - Dataset Timing Figures Folds And 132831 Wording]]"
---

# Decision: precompile all report figures as PDFs

## Decision

The Overleaf compile exceeded the free-plan time limit, and TikZ externalization made it worse (each figure triggers a full extra LaTeX run). With the researcher's approval, Tectonic 0.17.0 was installed in `E:\Thesis_Sandbox\tools\tectonic` (package cache in `tools\tectonic\cache`). All 21 `tikzpicture`s are now compiled once into `overleaf_report/figures/tikz/<chNN_figNN>.pdf` and included with `\includegraphics`. Their TikZ source is kept in `overleaf_report/figures_src/`. `tools/export_figures.py` regenerates them (12 pt, Times via mathptmx, 6 in text width, same as the report). Externalization lines were removed from `main.tex`.

To edit a figure later: edit its file in `figures_src/`, compile it with Tectonic (or Overleaf), and replace the PDF.

## Errors found by compiling and fixed

- **Chapter 4 forest plot (`fig:res_forest`) had its pair labels in reverse order** in every earlier compiled version: the top point (B2 minus B1, +0.0091) was labelled "B5 minus B4", and so on. Cause: `ytick=data` follows data order, not the symbolic-coordinate order. Fixed with an explicit `ytick` list; x ticks also thinned to stop overlapping.
- Fold figure: the "Test windows" and "Test HEADER" headings overlapped.
- 132831 sketch: the "player" label overlapped the centre circle.
- Literature timeline: the "Game state + video" box overlapped the FAANTRA and SoccerTrack v2 boxes (source of the old 3.2 pt overfull warning).
- Appendix: hyperref anchors of A.1 to A.5 clashed with Chapter 5 sections; `\theHsection`, `\theHtable`, `\theHfigure` now give unique anchors.

## Remaining warnings (accepted)

- Underfull line in the introduction (badness 1371) and two in the bibliography: loose spacing only.
- `@page.ii already defined`: the template's two title pages share roman page ii; harmless.

## Local-only note

Tectonic's LaTeX kernel lacks `\fpeval`, so the local build adds `\usepackage{xfp}` in a build copy only. Overleaf's kernel has `\fpeval`; the Overleaf files are unchanged for this.
