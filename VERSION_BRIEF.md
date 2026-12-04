---
type: version-brief
status: active
public_release: "Release 07"
historical_basis: "Release 06 plus N1 through N4 as executed, the v1.2 dataset track, B0–B5 training and evaluation, defensibility and literature work, 2026-09-22 to 2026-10-14"
updated: 2026-10-14
tags: [release, thesis, results, implementation, provenance]
related:
  - "[[README]]"
  - "[[START_HERE]]"
  - "[[RELEASE_HISTORY]]"
  - "[[CURRENT_STATE]]"
  - "[[29_results_and_evidence/RESULTS_INDEX]]"
---

# Version Brief — v0.11.4

## Release 07 corrections - Release 07 Corrections (`v0.7.1`)

Period: 2026-10-14 package plus the 2026-10-27/28 vault reconciliation. Notes written 2026-12-04.

- Brings `main` up to Release 07. Before this, `main` stopped at Release 06.
- `v0.7.0` is not moved. It points to the 2026-10-28 state, after reconciliation, while the Release 07 brief describes the 2026-10-14 state. Read `v0.7.0` as Release 07 plus that reconciliation.
- Stops tracking `.claude/` agent tooling and the empty `Untitled.base` and `Untitled.canvas` files.
- Adds the `release-07` alias tag.

## Release 08 - Post-Release Verification (`v0.8.0`)

Period: 2026-10-28 to 2026-11-01. Notes written 2026-12-04.

- B0-B5 headline numbers re-checked against primary result files.
- Match-level significance at n = 9: the verdict stays not significant.
- N2 5 fps full re-extraction recorded as complete (18 of 18 halves).
- Bridge to the claude.ai Desktop Project record (`claude_sync/`).
- Entry points: `29_results_and_evidence/RESULTS_INDEX.md`, `32_provenance_and_governance/CLAUDE_SYNC_BACKFILL_2026-10-28.md`, the Release 08 spine in `KNOWLEDGE_GRAPH.md`.

## Release 09 - B2-B5 Retrain on Normalized Inputs (`v0.9.0`)

Period: 2026-11-01. Notes written 2026-12-04.

- B2-B5 retrained after finding that state and relation inputs had no normalization.
- The vault records the same model ranking, with every change inside the original run's noise.
- No claim yet on the B4/B5 relations result at this point.
- Entry points: `29_results_and_evidence/B2_B5_RETRAIN_2026-11-01.md`, `30_failures_and_fixes/`, the Release 09 spine in `KNOWLEDGE_GRAPH.md`.

## Release 10 - Full-History Audit and Instructor Deliverables (`v0.10.0`)

Period: 2026-11-01 to 2026-11-02. Notes written 2026-12-04.

- Full chronological audit, instructor-style critique, publisher value review and two-day plan.
- Supervisor brief of 2026-10-19 cross-checked against the vault.
- B5 redundancy recorded as a limitation.
- Entry points: `AUDIT_TIMELINE_2026-11-01.md`, `INSTRUCTOR_CRITIQUE_2026-11-01.md`, the Release 10 spine in `KNOWLEDGE_GRAPH.md`.

## Release 11 - Diagnostic Reframing, Thesis Report and Defense (`v0.11.0`)

Period: 2026-11-03 to 2026-11-16. Notes written 2026-12-04.

- Leave-one-match-out validation (n = 9) of B3, B4 and B5, and a paired relation-dropout test. What may be claimed is set by `31_defensibility_and_positioning/CLAIM_WORDING_RULES.md`.
- Research questions reframed to three diagnostic questions (2026-11-08).
- Current title (2026-11-11): *Positions Over Pixels? What a Fused Model Uses to Anticipate Football Actions*. Older notes that show *State Over Pixels?* are superseded.
- Thesis report sources in `10_writing/overleaf_report/`, audited on 2026-11-16. The older copy in `10_writing/latex/` was not updated by that audit.
- Publication drafts in `11_publication/` and defense materials in `12_defense/`.
- Not included: work after 2026-11-16 and generated `.zip` packages.
- Entry points: `14_decisions/`, `29_results_and_evidence/RQ2_ANSWER.md`, `29_results_and_evidence/LOMO9_FULL_TABLE_AND_DROPOUT_PAIRED_2026-11-08.md`, the Release 11 spine in `KNOWLEDGE_GRAPH.md`.

## Release 11 corrections (`v0.11.1`)

Period: 2026-12-04.

- Dead links are removed. Files that are not in the repository are marked "(not in this repository)".
- Result notes now list the decision notes that cite them.
- B4 "remove video" probe corrected from -0.3% to -0.4%. The conclusion is unchanged.
- Known open issues, including unsupported figures in `MASTER_PORTAL.html`, are listed in `14_decisions/2026-12-04 - B4 Remove Video Probe Corrected And v0.11.1.md`.
- Wikilinks resolve in Obsidian. GitHub shows them as plain text.

## Release 11 corrections (`v0.11.2`)

Period: 2026-12-04.

- The one-fold dropout figure (0.1121 to 0.1497) is replaced in the portal, drafts, slides and Figure 3 by the nine-match result: 0.1229 to 0.1374 mAP10, 8 of 9 matches, paired t p = 0.028, exact Wilcoxon p = 0.055.
- B0 mAP9 corrected to 0.0752. Portal title, column names and several unsupported statements corrected.
- Other retired wording is still present in some drafts. It is listed in `14_decisions/2026-12-04 - Dropout Claim Corrected In Drafts And v0.11.2.md`.

## Release 11 corrections (`v0.11.3`)

Period: 2026-12-05.

- Wording that the claim rules retire is removed from the defence, publication, positioning and writing drafts, and from Figure 1. Unsupported guidelines are replaced by the report's limitations or deleted.
- The B5 nine-match mean is 0.1409 in the live drafts.
- The thesis report is unchanged. The edited LaTeX drafts were not compiled.
- The drafts still hold the previous title and other unsupported statements. They are listed in `14_decisions/2026-12-05 - Retired Wording Removed From Drafts And v0.11.3.md`. Do not use the drafts as they stand.

## Release 11 corrections (`v0.11.4`)

Period: 2026-12-05.

- The drafts now carry the current title and the report's statements on the window and horizon, data audit, cleaning, excluded match, video branch and player-removal test.
- The thesis report is unchanged. The edited LaTeX drafts were not compiled.
- Details and open points: `14_decisions/2026-12-05 - Current Title And Unsupported Claims Fixed In Drafts And v0.11.4.md`. That note supersedes the open list of v0.11.3.

---

# Version Brief — Release 07

## Release identity

**Project:** Thesis Research Project — Evaluating Game-State Fusion for
Short-Horizon Ball Action Anticipation in Football
**Public release:** Release 07 — Implementation and B0–B5 Results
**Historical basis:** Release 06 plus everything executed from N1 (2026-09-22)
to the vault update of 2026-10-14
**Previous public release:** Release 06 (pre-implementation gate extension)

## Plain-language summary

Release 06 stopped just before the first notebook ran. Release 07 records
what happened next: N1 and N2 ran, the public dataset turned out to have been
revised under the project, a second, pinned data track was built and checked,
two problem matches were tested and decided on, and all six model variants were
trained and evaluated on five grouped folds. Game state shows a consistent
directional benefit over video alone, relation-aware modelling shows none
overall, and no difference is statistically significant with five folds. The
release also records every bug that was caught, the limitations, the wording
the thesis may use, and where every primary file lives.

## What changed

1. Six new folders: `27_data_pipeline_execution/`, `28_model_training/`,
   `29_results_and_evidence/`, `30_failures_and_fixes/`,
   `31_defensibility_and_positioning/`, `32_provenance_and_governance/`
   (64 notes including one index per folder).
2. 22 new decision notes in `14_decisions/` (2026-09-22 to 2026-10-01).
3. New root entry point [[START_HERE]] for any human or AI reader.
4. Three new diagrams (mermaid) under `docs/diagrams/` (architecture,
   experiments, knowledge_graph).
5. Release 07 sections appended to the decision log, experiment log and
   status, session log, version history, migration manifest, roadmap, dataset
   documentation, error log, implementation and writing status, gate summary,
   pipeline decision and replication status.
6. `README.md`, `ARCHITECTURE.md`, `CURRENT_STATE.md` and this brief rewritten;
   a Release 07 row added to `RELEASE_HISTORY.md`; Release 07 sections added
   to `KNOWLEDGE_GRAPH.md` and `GRAPH_AUDIT.md`.
7. Obsidian link repair across 30 existing notes and `.obsidian/app.json`
   (approved by the researcher, logged in
   [[32_provenance_and_governance/VAULT_LINK_REPAIR_2026-10-14]]).

## Why it changed

The results exist and the thesis must be written from them. Until now the
record of this work lived in chat summaries, Project documents and memory
notes that disagreed with each other in places. This release puts it into one
linked, versioned record, with each number labelled VERIFIED (read from a
primary Drive file) or SECONDARY (recorded from run output).

## What we were trying to learn

RQ1: does explicit player game state improve short-horizon BAA over
visual-only? RQ2: does relation-aware modelling add value beyond a flat
representation of the same information?

## Current understanding

- RQ1: B2 (state) 0.1350 and B3 (fusion) 0.1334 vs B1 (visual) 0.1270 mean
  mAP10, each ahead on 4 of 5 folds — a consistent trend, not significant
  (Holm p = 1.0; minimum possible p at n = 5 is 0.0625).
- RQ2: B4 0.1258 and B5 0.1285 trail B3 overall; DRIVE and TACKLE gain under
  both scorers; nothing significant; scoped to ~1.5M parameters.
- The data curve was still rising at 100 % of training matches.

## Remaining uncertainty

Statistical power, single seed, GSR zero offset (supported, not proven), the
unexplained 132877 H1 residual and its post hoc release, no independent
replication. See [[31_defensibility_and_positioning/LIMITATIONS_REGISTER]].

## Next direction

Write the thesis from [[29_results_and_evidence/RESULTS_INDEX]] under
[[31_defensibility_and_positioning/CLAIM_WORDING_RULES]]; close the cheap open
items in [[31_defensibility_and_positioning/OPEN_ITEMS]].

## What remained unchanged

Every Release 01–06 note keeps its content. Existing logs were appended to,
not rewritten. The nested `Release_01_…` and `Release_05_…` snapshot folders
were not touched. The only edits inside older notes are the mechanical link
repairs listed in item 7.

## What migrated or was deprecated

Migrated into the vault: the content of the claude.ai Project's `claude/`
documents and memory notes for 2026-09-22 to 2026-10-14 (as linked notes, with
sources cited). Deprecated as current-state references: the v1.0 window counts
(8,917 / 8,897), the 8-match census, and the `00_project_governance/CURRENT_STATE.md`
snapshot (kept for history). See [[17_migration/MIGRATION_MANIFEST]].

## Historical continuity

This release is built as a complete working tree on top of the Release 06
commit (`0024b96`, tag `v0.6.0`), which was verified identical to the local
vault before any change. Release 07 is committed on top of it and tagged
`v0.7.0`; nothing earlier is amended or rebased. Previous versions of the four
rewritten root files remain in git history at `v0.6.0`.
