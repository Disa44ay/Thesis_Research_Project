# Thesis Research Project — Release 11

Latest version in this snapshot: `v0.11.4`, corrections to Release 11.

The notes below are cumulative since Release 07. The text after them is the Release 07 overview, kept as written; its results are the Release 07 results.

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

# Release 07 overview

## 1. Project Overview

Evaluating Game-State Fusion for Short-Horizon Ball Action Anticipation in
Football. The project tests whether synchronized player game state (positions,
velocities, team relations from SoccerTrack v2 Game State Reconstruction)
helps a model anticipate ball actions in the next 5 seconds, compared with
video alone, under one shared model and a common evaluation protocol.

**Release 07 — Implementation and B0–B5 Results** records N1 through N4 as
executed: the dataset drift and the pinned v1.2 track, the held-match
decision, data cleaning, training of all six variants on five grouped folds,
evaluation with two scorers, significance tests, and the limitations.

Start with [[START_HERE]], then [[CURRENT_STATE]].

## 2. Results at a glance (main protocol, mean mAP10 over 5 folds)

| B0 floor | B1 visual | B2 state | B3 fusion | B4 flat rel. | B5 rel.-aware |
|---|---|---|---|---|---|
| 0.0677 | 0.1270 | **0.1350** | 0.1334 | 0.1258 | 0.1285 |

No pairwise difference among B1–B5 is significant (Wilcoxon, n = 5, Holm
p = 1.0). Details: [[29_results_and_evidence/RESULTS_INDEX]].

## 3. Research Questions

- RQ1: does explicit player-level game state improve short-horizon BAA over a
  visual-only model? → [[29_results_and_evidence/RQ1_ANSWER]]
- RQ2: if so, does relation-aware modelling add value beyond a flat
  representation of the same information? → [[29_results_and_evidence/RQ2_ANSWER]]

## 4. Tech stack

| Tool | Role |
|---|---|
| Google Colab (CPU; A100/T4 GPU) | all notebook execution |
| Google Drive | code modules, artifacts, result JSONs, release lock |
| Hugging Face (pinned commit) | dataset source, verified downloads |
| PyTorch, torchvision ResNet-18 | frozen visual features, B1–B5 models |
| SciPy | Hungarian matching, Wilcoxon tests |
| SoccerNet 0.1.62 | official FAANTRA-protocol scorer |
| Obsidian + Git | this research record |

## 5. Architecture

```
SoccerTrack v2 (pinned commit 325bd4c5) -> N1 acquire/validate (v1.2)
-> D9 cleaning (9,928 windows, 9 matches) -> N2 visual features (5 FPS ResNet-18)
-> N3 pre-flight / prep (folds, weights, game state, relations)
-> N3_Train B0-B5 x 5 folds -> N4 aggregation (two scorers, Wilcoxon)
-> results, limitations, thesis
```

See [[ARCHITECTURE]] and [[docs/diagrams/experiments/data_to_results_pipeline_r07]].

## 6. Project Structure

Numbered folders `00_` to `26_` hold Releases 01–06 (topic search, literature,
datasets, proposal, feasibility, gates, pipeline design). Release 07 adds:

| Folder | Holds |
|---|---|
| `27_data_pipeline_execution/` | N1/N2 runs, dataset drift, release lock, alignment checks, held-match test, cleaning, counts |
| `28_model_training/` | pre-flight, prep, B0–B5 architecture, training infrastructure, evaluation protocol, N4 |
| `29_results_and_evidence/` | results, significance, RQ answers, diagnostics, data-efficiency, GSR check, workbook record |
| `30_failures_and_fixes/` | one note per real bug |
| `31_defensibility_and_positioning/` | verdict, limitations, wording rules, literature gap, open items, future work |
| `32_provenance_and_governance/` | source stores, accounts, Drive inventory, cross-chat protocol, governance, link repair |
| `14_decisions/` | decision notes, including 22 new ones |

## 7. Evidence boundary and limitations

Numbers are labelled VERIFIED (read from a primary Drive file) or SECONDARY
(recorded from run output in a Project document). Main limits: five folds,
single seed, a still-rising data curve, an alignment assumption supported but
not proven, no independent replication.
[[31_defensibility_and_positioning/LIMITATIONS_REGISTER]].

Large data, checkpoints, notebooks and the results workbook are not in this
repository; see [[32_provenance_and_governance/SOURCE_STORES_MAP]].

## 8. History

[[RELEASE_HISTORY]], [[VERSION_BRIEF]], [[GRAPH_AUDIT]],
`18_version_history/VERSION_HISTORY.md`.
