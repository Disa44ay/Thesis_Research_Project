## Decision

In the Overleaf report (`10_writing/overleaf_report/`), fonts, heading styles, heading spacing, caption and contents styles are defined only in `preamble/01_layout_settings.tex` (copied from the EDU template `Format/main.tex`). Each section file controls spacing only: `{\WordSpacing{n} ... \par}`, `\vspace`, list `itemsep`/`topsep`.

Enforcement: after `\begin{document}`, `\titleformat` and `\titlespacing` raise a compile error. Font size commands, `\captionsetup` and heading-like bold text are banned by the written rule in `main.tex` and `E:\Thesis_Sandbox\CLAUDE.md`, not by code, because locking them in code risks breaking package internals that could not be test-compiled here.

Exception: `front_matter/01`-`04` (title pages, board of examiners, declaration) keep the template's fixed font sizes.

## Why

The user wants every chapter, section, subsection and paragraph to follow one style, with per-file freedom limited to spacing (first used to fit the AI disclosure on one page at 1.5 spacing).

Related: [[14_decisions/2026-11-07 - Overleaf Report Package Structure]].

## Amendment 2026-11-08: drawing packages added (researcher approved)

- `preamble/01_layout_settings.tex` now also loads `tikz` (libraries arrows.meta, positioning, fit, calc, backgrounds), `pgfplots` (compat 1.18) and `booktabs`. They are drawing and table packages, not font packages, so the format lock still holds.
- Section files may use them, but must not set font sizes inside them: no `font=\small` or similar in TikZ or pgfplots options.
- `10_writing/latex/main_edu.tex` received `tikz` and `pgfplots` too. It already had `booktabs`.
- First used in Chapter 3 (Methodology), which hard-codes 6 TikZ/pgfplots figures and leaves 1 image placeholder. The placeholder expects `figures/thesis_align_box_overlay_117092_H1_v12.jpg`, copied from `Thesis_Project_v12/docs/images/thesis/05_alignment/`.
- 2026-11-08, later: `\setlength{\emergencystretch}{2em}` added to the layout file (and before `\begin{document}` in `main_edu.tex`). It fixes overfull lines in justified text and headings. Spacing only, no font change. Table text columns in Chapter 3 now use `>{\raggedright\arraybackslash}p{...}`.
- 2026-11-09: `longtable` added to the layout file and to `main_edu.tex`, for the 19-row supporting-papers table in Section 2.11. It is a table package, not a font change.
