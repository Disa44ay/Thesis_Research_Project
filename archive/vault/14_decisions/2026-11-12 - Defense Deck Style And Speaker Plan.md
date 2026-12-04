---
type: decision
status: decided
date: "2026-11-12"
decided_by: "researcher (reference deck, cover and footer fixes, defense date, speaker rule), main agent (slide plan, cuts, image choices)"
evidence: VERIFIED
sources:
  - "E:/Thesis_Sandbox/Format/presentation.pdf (Kienzle et al., CVsports at CVPR 2025; fonts and colours read from the PDF)"
  - "https://commons.wikimedia.org/wiki/File:East_Delta_University_logo.png (official EDU wordmark, transparent PNG, 1823 x 1200)"
related:
  - "[[14_decisions/2026-11-11 - Title Changed To Positions Over Pixels And Anticipation Framing]]"
  - "[[12_defense/DEFENSE_SLIDES_BLUEPRINT]]"
---

# Decision: defense deck style and speaker plan

## Style

- Follows the Kienzle et al. CVsports 2025 deck (`Format/presentation.pdf`), chosen by the researcher for its clean title page, readable font and topic-specific images.
- Arial throughout: slide title 26 pt black with a grey rule to the right edge; subtitle 20 pt green `#489324`; body 18 pt with key words in bold; captions 14 pt black, the same colour as body text (the reference's `#969696` was too faint on white; the researcher asked for captions as dark as normal text, 2026-11-12). Lines in diagrams use mid grey (about `#737373`) or darker for the same reason.
- Green edge tab with an angled bottom on content slides.
- Footer: page number and date bottom left; the official EDU wordmark bottom right in the researcher's chosen format (EDU, black rule, East Delta, University; maroon `#6A0B33` and black). The researcher's copy has a white background, so the deck uses the identical transparent wordmark from Wikimedia Commons: `Work/presentation_assets/edu_logo_wikimedia.png`. (Amended 2026-11-12: replaces an earlier stacked EAST / DELTA / UNIVERSITY footer.)
- Cover: same format as the reference but redesigned. A full-height green panel on the left holds the title, names ("Abdullah Abu Sayeed, Lazima Anwar Mishfa" on the first line, "Tanvir Haider Tamim" below, no IDs), supervisor (Sabbir Al Ahsan, Lecturer, Department of CSE, School of SOSET), "B.Sc. thesis defense, East Delta University" and the date. The full official logo supplied by the researcher (seal plus wordmark, transparent): `Work/presentation_assets/edu_logo_full_user.png`, top right.
- Cover panel texture (researcher's choice, 2026-11-12): vertical mowing stripes in two greens, with a half pitch drawn in light lines (boundary, penalty area, goal area, penalty spot and arc, corner arcs, centre circle cut by the halfway line on the bottom edge). Text sits between the penalty area and the centre circle.
- Previews: `Work/presentation_assets/preview_cover.png`, `Work/presentation_assets/preview_content.png`.
- On-slide content for all 15 slides: `Work/presentation_slide_content.md`, with every number taken from Chapters 1 to 4 of the Overleaf report. The white side shows a top-down pitch with players as linked points and the predicted pass as a green dashed line, with two small arrows labelled "player" and "prediction".
- Defense date: November 15th, 2026 (researcher).
- Rule: less text, more visuals; each slide carries one image tied to its topic.

## Slide plan (15 slides, 6 turns)

| Turn | Speaker | Slides |
|---|---|---|
| 1 | Teammate 1 (researcher) | 1 Cover; 2 The task |
| 2 | Teammate 2 | 3 What's known, what's open (Karki recognition vs our anticipation); 4 Three questions; 5 Dataset |
| 3 | Teammate 3 | 6 Four data traps fixed (RQ1) |
| 4 | Teammate 1 | 7 Six models built up step by step; 8 Two ways to link players |
| 5 | Teammate 2 | 9 A fair test and the scores; 10 Asking the model what it uses (remove vs replace) |
| 6 | Teammate 3 | 11 RQ2 result; 12 RQ3 result; 13 Limits and next steps; 14 Three answers; 15 Thank you |

Speaker rule (researcher): the core methodology returns to Teammate 1; Teammate 2 explains the evaluation half (folds, metric, probes) so the work is visibly shared. Estimated length about 9:55.

## Cut from the earlier 15-slide plan

- "One question, three answers" overview: the research-questions slide and the closing answer table already do this.
- Separate architecture slide: merged into slide 7, where the model diagram is built up one model at a time.
- Added slide 8 (the two relation encoders) because the RQ3 result needs them shown first.
- Speaker names removed from the footer; the reference deck has none.

## Slide 13 evidence (added 2026-11-12, researcher request)

- Night-half image: `Thesis_Project_v12/imports/v1_0/research_state/gate_e_multi_match/117092/H2/naive_index_overlay.jpg`, drawn with the frame-k-to-frame-k rule the models use (`Reports_Docs_Briefs/multi_match_offset_check.py:435`). Boxes visibly sit beside the players.
- YOLOv8 audit result files on disk (`Thesis_Project_v12/artifacts/gsr_box_yolo_audit_18half/`), mean share of tracking boxes matched, 40 frames per half: 117092 H2 0.052; 118577 H1 0.200; 118577 H2 0.232; 118575 H2 0.286; 132877 H1 0.409; 132877 H2 0.456. Chapter 3 cites only 132877 H1 (41%). The checkpoint lists all 18 halves as done, but only these 6 result files are stored locally.
- The 5% night figure cannot separate misplaced boxes from YOLOv8 missing players in the dark.
- Added to the thesis 2026-11-12 (researcher request): Chapter 3, alignment-check paragraph (`overleaf_report/chapters/03_methodology.tex` line 119, mirrored in `latex/sections/03_methodology.tex` line 116). The old sentence ("on one half matched only 41%") now reads: six halves, 20 to 46% matched in five, 5% in the night half of 117092, with the two possible causes stated. Zip rebuilt; local Tectonic build clean (79 pages, no overfull boxes, no undefined references). Chapter 5 limitations ("visibly misaligned in two night halves") still agree and were left unchanged.
- "Night video carries less visual information" is not claimed: nothing measures it.

## Build (2026-11-12)

- Deck file: `Work/Thesis_Defense_Deck.pptx` (15 slides, 960 x 540 pt), plus `Work/Thesis_Defense_Deck.pdf`. Built by `Work/presentation_build/build_deck.py` with python-pptx in `tools/venv_deck`; every element is a native text box, shape, line or image, so it stays editable. Speaker names are in each slide's notes. Renders checked with PowerPoint export (`Work/presentation_build/render/`).
- Canva: the Canva connector's upload rejects PPTX ("Unsupported file format PPTX"), and an uploaded PDF (file id `oAHapKcGGxc`) is stored as a file, not a design. Canva's help centre says a PPTX added through Uploads opens as an editable design. The researcher imports the PPTX there; the connector can then read and edit that design.
- Schematic elements, said so in notes or captions: the fold strip on slide 9 (not the real match order), the player positions on slides 1, 5 and 8, and the attention weights on slide 8.

## Presenter guide (2026-11-12)

- `Work/Defense_Presenter_Guide.docx` (18 pages): one mind map per slide (show, say, read, watch out), how to explain each slide, the thesis sections to read, and 19 FAQs with answers and section references. Built by `Work/presentation_build/build_guide.py` from `guide_content.py`; numbers checked against Chapters 1 to 5.
- The second training run (normalized inputs, unified 5 fps video, same order B2 > B3 > B5 > B4) had been dropped from the slide content when the plan was cut to 15 slides. The guide now has Teammate 2 say it on slide 9, and it is FAQ 2. Backup slides listed in the content file were never built in the PPTX.

## Amendment 2026-11-12: second-run slide, backups and new speaker split (researcher)

- New slide 10, "Second run: fixing the input scale", placed after the scores slide so only the slides after it move by one. It shows run 1 vs run 2 mean mAP10 for B2 to B5 (0.1350 to 0.1452, 0.1334 to 0.1320, 0.1258 to 0.1204, 0.1285 to 0.1268; axis from 0.10), the unchanged order B2 > B3 > B5 > B4, and B4's relation share 72% to 40% (Section 4.6.1). Slide 9 gets one line pointing to it.
- Speakers (researcher): Abdullah 1, 2, 8, 9, 10; Lazima 3, 4, 5, 11, 12; Tamim 6, 7, 13, 14, 15. Slide 16 is the thank-you slide and not counted. This supersedes the turn table above.
- Backup slides 17 to 22 built: Karki comparison; probes for all models with the five-seed rerun; official scorer; relations per class; training-data curve (Appendix A.4); DRIVE vs PASS errors. All values from Chapters 2 to 4 and Appendix A.4.
- Deck, PDF, presenter guide and `Work/presentation_slide_content.md` updated to this numbering. The copy already imported into Canva is the old 15-slide version and must be re-imported.

## Amendment 2026-11-13: restructure to thesis section names (researcher)

- Talk stays at 10 minutes. New order (27 slides): 1 Cover, 2 Contents, 3 Introduction (with the task bar), 4 Literature Review, 5 Research Gap, 6 Research Questions, 7 Dataset, 8 Data Audit (RQ1), 9 Data Cleaning, 10 to 11 Model Architecture (two slides, points left, top-to-bottom flow right), 12 Model Ladder, 13 Relation Encoders, 14 Main Benchmark (both runs, real fold matches), 15 What the Fused Model Uses (RQ2, probes merged in), 16 Relation Encoding (RQ3), 17 Limitations and Future Work, 18 Conclusion, 19 to 20 References (30 entries, draft order), 21 Thank you, 22 to 27 backups. Slide titles follow the thesis section names.
- Merges agreed: Problem Formulation into Introduction; Diagnostic Probes into RQ2; the second-run slide into Main Benchmark.
- Literature Review: FAANTRA (CVPR Workshops 2025), SoccerTrack v2 (preprint, no venue), Karki et al. (CVPR Workshops 2026, CVsports), Ochin et al. (ICPRAM 2025). Venues checked on 2026-11-13: Karki at openaccess.thecvf.com/content/CVPR2026W/CVsports; Somers et al. (GSR) at CVPR 2024 Workshops (CVsports); SoccerTrack v2 only on arXiv (2508.01802). `references.bib` still lists Karki and GSR as arXiv preprints; not changed (researcher to decide).
- Research Gap redrawn as a task-by-input map from the gap table after Section 2.7, papers by name only.
- Cover, corner tab and thank-you panel use a grass photo supplied by the researcher (Pinterest pin, original source and licence unknown; `Work/presentation_assets/pin_bg/pin_original.jpg`), darkened 38% behind text. Not for published material.
- Speaker split deliberately left open (researcher decides after the deck is final); speaker notes carry no names.
- Built by `Work/presentation_build/build_final.py` from the approved previews. PDF: `Work/Thesis_Defense_Deck_v2.pdf` (the old PDF was locked by another program).
- Speaker split (researcher, 2026-11-13): Sayeed 1, 2, 3, 10, 11, 12; Lazima 4, 5, 6, 13, 14, 15; Tamim 7, 8, 9, 16, 17, 18. Slides 19 to 27 are not presented. Supersedes all earlier splits.
- `Work/Defense_Presenter_Guide.docx` rewritten for the 18-slide deck with this split (names only, no "Teammate"), a code-to-name table for B0 to B5, and backup slides 22 to 27. `Work/presentation_slide_content.md` still follows the old order.
- Introduction slide (approved 2026-11-13): the instructor asked for the task to come after the introduction. Two earlier drafts repeated the Research Gap and Dataset content and were dropped. Final: on the left, two small goalkeeper drawings contrast detection/recognition (a commentator naming the shot after the kick) with anticipation (a goalkeeper moving before the shot); on the right, the task (30 s observed, 5 s ahead). The analogy is the researcher's, not from the thesis; it matches Chapter 1's point that related work studies events visible in the input.
- Deck rebuilt with this Introduction; speaker names are now in every slide's notes (slides 19 to 27 marked not presented). Guide slide 3 updated.
- 2026-11-13, later (researcher): all greens changed to a deep grass green `#2D5A27` (light tint `#D9E4D5`), taken from the tones of the grass photo; subtitles use the same deep green. The 10 action classes moved from the Introduction to the Dataset slide. Slides no longer show the codes B0 to B5; they use Floor (no learning), Video only, Game state only, Video + game state, Flat relations, Attention relations. Speaker notes still use the codes, matching the thesis.

## references.bib corrections (2026-11-13, researcher request)

- `somers2024gsr` changed from arXiv preprint to its published version, from the CVF page (openaccess.thecvf.com, CVPR2024W/CVsports): Proceedings of the IEEE/CVF CVPR Workshops, 2024, pp. 3293-3305. Both `overleaf_report/references.bib` and `latex/references.bib`; zip rebuilt; local compile clean.
- `karki2025pixels` changed to its published version (researcher approved): Proceedings of the IEEE/CVF CVPR Workshops, 2026, pp. 9998-10008 (both bib copies; key kept). The numbers stay 77.8% vs 60.9%: the published CVPR PDF itself reports them, along with the edge ablation the thesis cites (positional 77.8, fully connected 71.4, no edges 68.9). The 70.4% vs 56.8% appears only in the abstract text on the CVF web page, which disagrees with the paper PDF. Local compile clean; zip rebuilt.

## Still open

- QR code target for the thank-you slide.
- `Work/presentation_script_sections.txt`, `Work/presentation_script_interactive.txt` and `Work/brief.txt` still follow the old 18-slide plan and the old title; to be regenerated from this plan.
- The exact typeface names of the EDU wordmark are not verified; the deck avoids retyping it by using image crops of the official file.
