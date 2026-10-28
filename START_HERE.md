---
type: entry-point
status: active
release: "Release 07"
updated: 2026-10-14
audience: "any human or AI reader opening this vault cold"
related:
  - "[[CURRENT_STATE]]"
  - "[[32_provenance_and_governance/CLAUDE_SYNC_BACKFILL_2026-10-28]]"
  - "[[VERSION_BRIEF]]"
  - "[[KNOWLEDGE_GRAPH]]"
  - "[[00_project_governance/PROJECT_RULES]]"
---

# Start here

This vault is the research record of the thesis **"Evaluating Game-State
Fusion for Short-Horizon Ball Action Anticipation in Football"**. It is one of
two separate Obsidian vaults. The other, `E:\Thesis\Reusable_Research_OS`, holds
the topic-free method. They do not link to each other with wikilinks.

## The project in five lines

1. Task: from 30 s of football video (plus, optionally, player game state),
   predict which of 10 ball actions happen in the next 5 s and when.
2. Data: SoccerTrack v2, panoramic video + Game State Reconstruction + Ball
   Action Spotting labels, pinned at Hugging Face commit `325bd4c5…`; 9 usable
   matches, 9,928 windows.
3. Models: B0 floor, B1 visual, B2 state, B3 fusion, B4 flat relations, B5
   relation-aware; one shared ~1.5M-parameter spine; 5-fold grouped CV.
4. Result: state-only and fusion are ahead of visual-only on 4 of 5 folds; no
   relation gain overall; **nothing significant at n = 5**.
5. Status: all training done (2026-10-03); write-up and open checks remain.

## Read in this order

1. [[CURRENT_STATE]] — what is confirmed and what is open, today.
   Also read [[32_provenance_and_governance/CLAUDE_SYNC_BACKFILL_2026-10-28]]
   alongside it — the synthesis of the claude.ai Desktop Project's own record
   (via the `claude_sync/` Drive bridge) merged with this vault's direct
   verification; it carries decisions and open items CURRENT_STATE does not
   have.
2. [[29_results_and_evidence/RESULTS_INDEX]] — the numbers.
3. [[29_results_and_evidence/RQ1_ANSWER]] and
   [[29_results_and_evidence/RQ2_ANSWER]].
4. [[31_defensibility_and_positioning/LIMITATIONS_REGISTER]] and
   [[31_defensibility_and_positioning/CLAIM_WORDING_RULES]].
5. How the data got there: [[27_data_pipeline_execution/DATA_PIPELINE_INDEX]].
6. How the models were built and trained:
   [[28_model_training/MODEL_TRAINING_INDEX]].
7. What went wrong and how it was caught:
   [[30_failures_and_fixes/FAILURES_INDEX]].
8. Decisions: [[14_decisions/DECISION_LOG]].
9. Where the primary files are: [[32_provenance_and_governance/SOURCE_STORES_MAP]].
10. Earlier history (topic search to feasibility, Releases 01–06):
    [[RELEASE_HISTORY]], [[KNOWLEDGE_GRAPH]], [[22_feasibility/FEASIBILITY_STUDY_REPORT]],
    [[25_gate_validation/GATE_STATUS_SUMMARY]].

## Evidence labels

| Label | Meaning |
|---|---|
| VERIFIED | read from a primary file (Drive result JSON, executed notebook output) |
| SECONDARY | recorded in a Project document or memory note from pasted run output; primary file not re-opened |
| HYPOTHESIS | a proposed explanation, not tested |
| UNKNOWN | not found in any source read |
| SUPERSEDED | replaced by a later note; kept for history |

## Rules any reader or AI must follow here

From [[00_project_governance/PROJECT_RULES]] and the researcher's standing
instructions:

- **Never invent** results, numbers, citations, decisions or status. Write
  Unknown / Not yet validated / Requires confirmation instead.
- **Never delete history.** Mark notes superseded and link the replacement.
  Append to logs; do not rewrite earlier sections.
- **Keep the two vaults separate.** Thesis-specific facts stay here; only
  general principles go to the Reusable Research OS vault.
- **Stop and ask** if anything unexpected appears mid-task (missing files,
  drift, inconsistent state). Do not continue and report afterwards.
- **Privacy:** author name and student ID fields are left blank on purpose in
  every AI-accessible proposal document. Never flag them as a gap and never
  suggest filling them in.
- **Binary result files** (e.g. the results workbook) are not stored in this
  vault; record their content and location instead.
- **Wording:** follow [[31_defensibility_and_positioning/CLAIM_WORDING_RULES]].
- **Links:** one line per wikilink, vault-root paths, no links into the other
  vault ([[32_provenance_and_governance/VAULT_LINK_REPAIR_2026-10-14]]).
- **Writing style:** plain, specific, the voice of the researcher who did the
  work; avoid generic AI vocabulary.

## What is deliberately not here

Raw data, model checkpoints, notebooks, the results workbook, chat
transcripts. The nested `Release_01_…` and `Release_05_…` folders are frozen
historical snapshots; do not edit them.
