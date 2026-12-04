---
type: decision
status: decided
date: "2026-11-16"
decided_by: "researcher (remove literature review figures, clean unused files, verify numbers and references, cite the published version of each paper), main agent (verification, which bibliography fields to change)"
evidence: VERIFIED
sources:
  - "Crossref API records for each reference (api.crossref.org), queried 2026-11-16"
  - "CVF Open Access pages (BibTeX and citation_firstpage/lastpage) for Karki 2026, Dalal 2025, Deliege 2021, Giancola 2018, Wang 2020, Gong 2022, Kendall 2018"
  - "arXiv abstract pages 2508.01802 (SoccerTrack v2, v2 of 5 Oct 2026, still a preprint), 2504.12021 (FAANTRA), 1804.04527 (SoccerNet), 2011.13367 (SoccerNet-v2); SciTePress page for Ochin et al.; openreview.net for Kipf 2017 and Loshchilov 2019; jmlr.org for Srivastava 2014; proceedings.mlr.press v162 for Huang 2022; papers.nips.cc for Vaswani 2017 and Zaheer 2017; docs.ultralytics.com/models/yolov8 for the YOLOv8 citation"
  - "29_results_and_evidence/*.md (every number in chapters 1, 3, 4, 5, abstract and appendix checked against these files)"
related:
  - "[[14_decisions/2026-11-12 - Defense Deck Style And Speaker Plan]]"
  - "[[14_decisions/2026-11-09 - Figures Precompiled As PDFs For Overleaf]]"
---

# Decision: final report audit, literature review figures removed, references verified

Scope: `10_writing/overleaf_report/` only. The older copy in `10_writing/latex/` was not changed (researcher chose cleanup of the Overleaf report only).

## Changes

- **Literature review figures removed** (researcher request, for the journal version): the timeline figure (`fig:lit_timeline`, with its introducing paragraph) and the spotting-versus-anticipation figure (`fig:spot_vs_anticipate`). No other file referenced them. Their files `figures/tikz/ch02_fig01.pdf`, `ch02_fig02.pdf` and `figures_src/ch02_fig01.tex`, `ch02_fig02.tex` were deleted. The previous zip is kept as `Work/Thesis_Report_Overleaf_before_2026-11-16.zip`.
- **Missing images added to the package**: `figures/thesis_align_box_overlay_117092_H1_v12.jpg` (from `Thesis_Project_v12/docs/images/thesis/05_alignment/`) so Figure 3.2 no longer prints its placeholder, and `edu_logo.jpg`, `edu_logo_inner.png` (from `10_writing/latex/`), which the title pages need but the zip did not contain.
- **References** (`references.bib`): every entry checked for authors, title, year, venue and pages against the publisher or official page. Corrections:
  - `jocher2023yolov8`: title "Ultralytics YOLOv8" and author order Jocher, Chaurasia, Qiu, as in the official Ultralytics citation (was "Ultralytics YOLO", Qiu second). Table 2.2 row renamed to match.
  - Pages added: `gong2022futr` 3052--3061, `kendall2018multitask` 7482--7491 (CVF), `pechpacheco2000diatom` vol. 3, 314--317.
  - DOIs added: `trajectron2020` (with LNCS series and Springer), `he2016deep`, `holm1979simple`, `efron1994introduction`, `pechpacheco2000diatom`.
- **No unused bibliography entries**: all 30 entries are cited.

## Kept as is, with reasons

- CVF papers keep the CVF Open Access page numbers (they match the CVF BibTeX and the authors' own citations). The IEEE Xplore versions of the same papers carry different page numbers (for example FAANTRA 6070--6081 in IEEE vs 6126--6137 on CVF); both are valid records of the same publication.
- `soccertrack_v2`, `battaglia2018relational` and `ba2016layernorm` stay as arXiv entries: no peer-reviewed version was found (SoccerTrack v2's Hugging Face page says the paper is in submission).
- `karki2025pixels`: CVF BibTeX confirms pp. 9998--10008 (CVPR Workshops 2026).

## Number check

Every number in the abstract, chapters 1, 3, 4, 5 and the appendix matched its source in `29_results_and_evidence/`, `28_model_training/N3_PREFLIGHT.md` (test HEADER per fold 6/7/5/6/3) or the decision notes (audit counts, 1,261 vs 18 px, YOLOv8 shares, compute hours as stated by the researcher on 2026-11-09). Means, sums and differences in the LOMO, retrain, share and window tables were recomputed and agree. "p < 0.02" for the flat encoder is correct: the exact Wilcoxon p for B3 vs B4 is 0.0195 (10/512), printed as 0.020 in Table 4.6.

Literature review claims checked against the papers: FAANTRA (5- or 10-second window, SN-BAA dataset released, 10 classes after dropping goals and free kicks, FUTR-based, mAP@delta and mAP@infinity), SoccerNet (500 games, 6,637 annotations, three classes, one-minute resolution), SoccerNet-v2 (about 300k annotations, camera shots, replay grounding), Ochin et al. (positions, velocity, team membership; GNNs with 3D CNNs end to end), Karki et al. (64 matches, 87,939 events, 10 classes, 77.8 vs 60.9 balanced accuracy), SoccerTrack (fish-eye, drone and GNSS data), SoccerTrack v2 (ten matches, 4K panoramic, twelve classes, GS-HOTA degrades with sequence length).

## Build

Local Tectonic build of a copy (with `\RequirePackage{xfp}` added in the copy only, as before): 78 pages, exit 0, no undefined references or citations, no placeholder images. Zip rebuilt with forward-slash paths: `Work/Thesis_Report_Overleaf.zip` (62 files).

## Noted, not changed

- Chapter 1 calls B5 the "graph encoder" once (Inputs list); everywhere else it is the attention encoder.
- The tail-video check classified 19 of 20 halves (one could not be classified, decision 2026-09-16); "10 of 20 halves" is the count found.
- `KNOWLEDGE_GRAPH.md` still says "12 verified keys" for the bibliography; the bibliography now has 30 verified entries.
