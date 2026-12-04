Migration Manifest

Preserved in this project vault

User profile, goals and constraints, domain exploration, dataset
findings, literature findings, PCBAS state, SoccerNet concepts, FOOTPASS
note, candidate research gaps, one-month execution plan, and decision
history.

The richer standalone versions of the supplied thesis notes were used
where available. The original Obsidian concept notes were retained for
graph continuity.

Mixed notes split

RESEARCH_STRATEGY.md, AI_WORKFLOW.md, and REUSABLE_PROMPTS.md contained
reusable system logic mixed with this thesis’s concrete constraints.

Generic logic moved to the Reusable Research OS.

The thesis-specific profile, domain priorities, execution limits, and
AI-role history were preserved in
[[15_ai_configuration/APPLIED_AI_RESEARCH_CONFIGURATION]].

Future lifecycle notes added

Topic lock, experiment status, implementation status, thesis and paper
status, publication status, defense status, current state, and session
history were added so the vault can track the entire journey instead of
stopping at research-gap discovery.

The combined migration package retains an unchanged source snapshot for
auditability.

Release 04 -> Release 05 migration (2026-09-10)

Previous state: Release 04 was execution-ready but the feasibility pilot
had not run.

New state: the pilot executed on match 117093 with a GO decision. This
migration:

1.  Rewrote [[../VERSION_BRIEF]], [[../README]], [[../ARCHITECTURE]],
    [[../RELEASE_HISTORY]], [[../00_project_governance/CURRENT_STATE]]
    to reflect the executed pilot. Superseded Release 04 wording is kept
    as clearly labeled historical text within those same files, not
    deleted.
2.  Added new files rather than overwriting old evidence:
    [[../22_feasibility/FEASIBILITY_STUDY_REPORT]],
    [[../22_feasibility/BAA_BENCHMARK_CONSTRUCTION]],
    [[../22_feasibility/BAS_GSR_RGB_SYNCHRONIZATION_FINDINGS]],
    [[../22_feasibility/ERROR_LOG]],
    [[../14_decisions/2026-08-20 - Feasibility Pilot GO Decision]],
    [[../14_decisions/2026-08-20 - Timestamp Based RGB GSR Alignment Rule]],
    [[../13_execution/ROADMAP]], [[../08_experiments/EXPERIMENT_LOG]],
    [[../03_datasets/DATASET_DOCUMENTATION]],
    [[../23_experiment_framework/EXPERIMENT_PROTOCOL]],
    [[../24_publication_positioning/RESEARCH_POSITIONING]].
3.  Updated (appended to, not replaced) [[../22_feasibility/FEASIBILITY_REPLICATION_STATUS]],
    [[../14_decisions/DECISION_LOG]], [[../16_session_history/SESSION_LOG]],
    [[../18_version_history/VERSION_HISTORY]],
    [[../08_experiments/EXPERIMENT_STATUS]],
    [[../09_implementation/IMPLEMENTATION_STATUS]].
4.  Left untouched: all Release 01-04 candidate, literature, decision,
    verification, and proposal material, including the superseded long
    proposal.

Reason: the feasibility pilot's execution is the single largest factual
change since Release 04 and needed to be reflected everywhere the
"not yet executed" status was previously recorded, while preserving that
Release 04 accurately described its own point in time.

Compatibility: no folder was renamed or removed. Three new numbered
folders were added (23_experiment_framework/, 24_publication_positioning/)
following the next available numbers after 22_feasibility/, avoiding the
numbering collision present in the earlier draft Release 05A package
(which had proposed 20_feasibility_validation/ and
21_architecture_update/, colliding with the existing 20_system_architecture/
and 21_proposal/). Feasibility-validation content was placed inside the
existing 22_feasibility/ folder instead.

------------------------------------------------------------------------

# Migration Manifest — Release 06 Addition

## New structure added at Release 06

```
Thesis_Research_Project/
├── 14_decisions/                                          (4 new files)
│   ├── 2026-09-14 - Gate H and Gate E Pre-Task Protocol Established.md
│   ├── 2026-09-14 - Four Notebook Pipeline Split.md
│   ├── 2026-09-15 - Gate H Resolved CPU Only Feasible.md
│   └── 2026-09-16 - Gate E Extension Run Across Ten Matches.md
├── 25_gate_validation/                                     (NEW folder)
│   ├── GATE_H_COMPUTE_FEASIBILITY_RESULTS.md
│   ├── GATE_E_MULTI_MATCH_OFFSET_RESULTS.md
│   └── GATE_STATUS_SUMMARY.md
├── 26_implementation_architecture/                         (NEW folder)
│   ├── FOUR_NOTEBOOK_PIPELINE_DECISION.md
│   ├── COMMON_PY_ARCHITECTURE.md
│   └── QUARANTINE_MECHANISM_DESIGN.md
├── docs/diagrams/architecture/system_architecture_r06.md   (NEW)
├── docs/diagrams/workflows/gate_h_gate_e_resolution_r06.md (NEW)
├── docs/diagrams/experiments/four_notebook_pipeline_r06.md (NEW)
├── ARCHITECTURE.md                                         (rewritten)
├── README.md                                               (rewritten)
├── VERSION_BRIEF.md                                        (rewritten)
├── RELEASE_HISTORY.md                                      (new row)
├── GRAPH_AUDIT.md                                          (rewritten)
├── 14_decisions/DECISION_LOG.md                            (appended)
├── 13_execution/ROADMAP.md                                 (appended)
├── CURRENT_STATE.md                                        (new root file)
├── 08_experiments/EXPERIMENT_LOG.md                        (appended)
├── 18_version_history/VERSION_HISTORY.md                   (appended)
├── 17_migration/MIGRATION_MANIFEST.md                      (this file)
└── 16_session_history/SESSION_LOG.md                       (appended)
```

Note: Thesis has no `CHANGELOG.md` and no `10_change_log/`/`11_session_history/`
folder pair — that layout belongs to the companion Reusable Research OS.
The paths above are this project's real Release 05 locations.

## Numbering note

`25_gate_validation/` and `26_implementation_architecture/` use the
next two free top-level numbers after the existing `24_publication_positioning/`
folder from Release 05, avoiding the folder-numbering collision problem
identified and fixed during Release 05 packaging (see
`RELEASE_05_MAPPING_REPORT.md`).

## Migration path

1. No Release 01-05 folder was renamed, moved, or removed.
2. `21_proposal/`, `22_feasibility/`, `23_experiment_framework/`,
   `24_publication_positioning/`, and everything numbered below them
   are unchanged and carried forward from the Release 05 snapshot.
3. Root files marked "rewritten" replace the equivalent Release 05
   file in full; their Release 05 versions remain readable in
   `Thesis_Project_Release_05_COMPLETE_CONTEXT.txt`.

## Compatibility considerations

- No existing external reference is broken; all Release 05 paths remain
  valid.
- N1's own artifacts (notebook outputs, dataset inventory, the specific
  132877 quarantine record) are not part of this migration and will be
  introduced in a future release's own migration manifest.

------------------------------------------------------------------------

# Migration Manifest — Release 07 Addition (2026-10-14)

## Old structure

Release 06 tree (folders `00_` to `26_`, root docs), commit `0024b96`, tag
`v0.6.0`. Work after 2026-09-22 existed only outside the vault: claude.ai
Project documents (`claude/…`), Project memory notes, the results workbook, and
Drive artifacts.

## New structure

```
Thesis_Project/
├── START_HERE.md                                   (NEW)
├── 27_data_pipeline_execution/   13 notes          (NEW)
├── 28_model_training/             8 notes          (NEW)
├── 29_results_and_evidence/      11 notes          (NEW)
├── 30_failures_and_fixes/        18 notes          (NEW)
├── 31_defensibility_and_positioning/ 7 notes       (NEW)
├── 32_provenance_and_governance/  7 notes          (NEW)
├── 14_decisions/                 +22 notes, DECISION_LOG appended
├── docs/diagrams/architecture/b0_b5_model_family_r07.md        (NEW)
├── docs/diagrams/experiments/data_to_results_pipeline_r07.md   (NEW)
├── docs/diagrams/knowledge_graph/release_07_reasoning_chain_r07.md (NEW, new subfolder)
├── README.md, ARCHITECTURE.md, CURRENT_STATE.md, VERSION_BRIEF.md   (rewritten)
├── RELEASE_HISTORY.md, KNOWLEDGE_GRAPH.md, GRAPH_AUDIT.md           (appended)
├── FILE_INTEGRITY_SHA256.txt                                       (regenerated)
└── appended: 03_datasets/DATASET_DOCUMENTATION, 08_experiments/EXPERIMENT_LOG,
    08_experiments/EXPERIMENT_STATUS, 09_implementation/IMPLEMENTATION_STATUS,
    10_writing/THESIS_AND_PAPER_STATUS, 13_execution/ROADMAP,
    16_session_history/SESSION_LOG, 18_version_history/VERSION_HISTORY,
    22_feasibility/ERROR_LOG, 22_feasibility/FEASIBILITY_REPLICATION_STATUS,
    25_gate_validation/GATE_STATUS_SUMMARY,
    26_implementation_architecture/FOUR_NOTEBOOK_PIPELINE_DECISION,
    00_project_governance/CURRENT_STATE, this file
```

Folder numbers 27–32 are the next free numbers after `26_`.

## Migration path

1. Checkpoint: local vault verified identical to `v0.6.0` before any change.
2. Link repair on 30 existing notes and `.obsidian/app.json` (approved;
   [[32_provenance_and_governance/VAULT_LINK_REPAIR_2026-10-14]]).
3. Content from Project documents and memory written as atomic notes, each
   citing its source; key result numbers re-read from Drive primary files.
4. Logs appended; four root files rewritten; audit and hashes regenerated.

## Compatibility

No Release 01–06 path was renamed, moved or removed. Cross-vault wikilinks
were turned into plain-text references; anything that relied on those links as
graph edges now reads the text instead. The `RELATED_WORK_MATRIX.md` garbled
links remain as before.

## Deprecated

As current references (kept as history): v1.0 counts (8,917 / 8,897), the
8-match census, Release 06 `CURRENT_STATE.md` content, the "5.4M parameters"
figure.

------------------------------------------------------------------------

# Migration Manifest — ECC Capability Layer Recovery (2026-10-27)

## Background

A local-only git branch `master` (never pushed to `origin`, rooted at its own
"checkpoint: pre-ECC-integration" commit with no shared ancestor with `main`) held a
`.claude/` tooling layer — added 2026-09-13 per commit `69ee986` "feat: add ECC capability
layer (skills, agents, hooks, memory vault)" — plus `AUDIT_FIX_LOG.md`. None of the three
prior migration entries above (Release 05/06/07) mention this layer; it was effectively
orphaned when the vault was flattened out of the old per-release-folder layout. Full
investigation: `_meta/conflicts.md` (chat source: `chat:E--Thesis-Thesis-Project/5fa19c0c-...#L1148-1255`).

## What was recovered

- `.claude/agents/` — `architect.md`, `doc-updater.md`, `docs-lookup.md`, `planner.md`
- `.claude/hooks/quarantine_guard.py` — blocks Edit/Write/MultiEdit from reintroducing
  quarantined match 132831 into active code/data/config without exclusion context.
- `.claude/hooks/linkedin_guard.py`
- `.claude/memory/project-vault.md` — a frozen Release-05-era convenience summary.
- `.claude/rules/INDEX.md`, `PROPOSED_CURRENT_STATE_ADDITIONS.md`, `PROPOSED_IMPROVEMENTS.md`
- `.claude/settings.json` — wires the two hooks above plus a `continuous-learning-v2` skill's
  observe hooks into `PreToolUse`/`PostToolUse`.
- `.claude/skills/` — `search-first`, `iterative-retrieval`, `unified-memory`,
  `continuous-learning-v2`, `verification-loop`, `eval-harness`, `autonomous-loops`.
- `AUDIT_FIX_LOG.md` (root) — historical fix log from the Release 01/05 repair work.

Not recovered: the one stash entry on top of `master` (`stash@{0}`, pre-release-06-branch-switch
edits) — it diffs against the old per-release-folder paths and duplicates/renames diagram files
already superseded by the current layout; left untouched as historical record only, per
`_meta/conflicts.md`.

## Changes made during recovery (not a verbatim copy)

- `.claude/rules/INDEX.md` — the 5 links under "Native project rules" pointed at
  `../../Thesis_Research_Project_Release_05_Executed_Feasibility_Study/Thesis_Research_Project/...`,
  which no longer exists at this vault's root; repointed to the same files' current flat-layout
  locations (e.g. `../../00_project_governance/PROJECT_RULES.md`). Verified each target exists.
- `.claude/memory/project-vault.md` — same link-path fix (5 links), plus a prepended notice: this
  file was already self-described as "spot-check, Release-05-vintage" when written, and is now
  further out of date (B0–B5 have since run with real results; match 132877 was also quarantined,
  so "9 of 10 matches usable" is wrong — see `00_project_governance/CURRENT_STATE.md`). Original
  Release-05 content below the notice is unchanged.
- `AUDIT_FIX_LOG.md` — prepended a recovery notice; the log entries themselves (describing the
  old per-release-folder layout) are left exactly as written, since they're a historical record,
  not a live index. Noted that the log's one `NEEDS-HUMAN-REVIEW` item (the two proposal PDFs)
  was in fact resolved later: the current vault has them disambiguated at
  `Thesis_Project_Release_05_.../21_proposal/current/Thesis_Proposal_Concise_Verified.pdf` and
  `.../21_proposal/archive/` (two clearly-named archived variants) — the log just never got that
  update, because it was stuck on the orphaned branch.

## Compatibility

No existing `main`/`vault-reconciliation` file was renamed, moved, or removed. The four
`.claude/agents/*.md` files added in this session's own Phase 0 (`vault-decider.md`,
`vault-fetcher.md`, `vault-qa.md`, `vault-drive.md`) do not collide with any recovered agent
name. `.claude/settings.json`'s hooks are new to `main` — they will run on future Edit/Write/
MultiEdit calls in this project from here on (quarantine guard + linkedin guard + the
continuous-learning-v2 observe hooks); flagged here so that's not a surprise later.

## Addendum (Phase 2 batch 2, same recovery)

Two more items recovered from `master`, found via chat batch 2
(`chat:E--Thesis-Thesis-Project/93b0576e-...jsonl`):

- `PUBLICATION_FEASIBILITY_CRITIQUE_2026-09-13.md` (root) — restored verbatim from master
  commit `50f4ace`, with a prepended notice pointing to the later notes that resolved its
  open findings (Gate H, Gate E, B0-B5 results). Not referenced from anywhere else in the
  vault previously (new content, not a replacement).
- A standing "hard stop-condition on anomalies" rule, established 2026-09-12 in chat but never
  written to any durable file — added as an "Update 2026-09-12" entry in
  `00_project_governance/PROJECT_RULES.md`, same style as that file's existing dated updates.
