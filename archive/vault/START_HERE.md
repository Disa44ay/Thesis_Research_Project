---
type: entry-point
status: active
release: "Release 08"
updated: 2026-11-06
audience: "any human or AI reader opening this vault cold"
related:
  - "[[CURRENT_STATE]]"
  - "[[10_writing/THESIS_AND_PAPER_STATUS]]"
  - "[[11_publication/PUBLICATION_STATUS]]"
  - "[[12_defense/DEFENSE_STATUS]]"
  - "[[31_defensibility_and_positioning/DEFENSIBILITY_VERDICT]]"
---

# Start here

> **Interactive Web Dashboard:** For immediate browser access to all tools, slides, simulators, posters, and Overleaf ZIP archives, open the unified [`MASTER_PORTAL.html`](MASTER_PORTAL.html).

This vault is the research record of the thesis **"Positions Over Pixels? What a Fused Model Uses to Anticipate Football Actions"** (title set 2026-11-11; before that *State Over Pixels? Data Pitfalls, Modality Use and Relation Encoding for Ball Action Anticipation in Football*, briefly *…Relation Encoding in Football Ball Action Anticipation*, reworded the same day; previously *State Over Pixels: Efficient Kinematic Bottlenecks and Relational Regularization in Multi-Agent Action Anticipation*, 2026-11-07; before that *When Does Structure Hurt? Diagnosing Multimodal Redundancy and Relational Inductive Biases in Ball Action Anticipation*; originally *Evaluating Game-State Fusion for Short-Horizon Ball Action Anticipation in Football*). It is one of two separate Obsidian vaults. The other, `E:\Thesis\Reusable_Research_OS`, holds the topic-free method. They do not link to each other with wikilinks.

## The project in five lines

1. **Task:** Ball action anticipation: from 30 s of match history, predict every ball action of 10 classes in the next 5 s.
2. **Data:** SoccerTrack v2, panoramic video + Game State Reconstruction + Ball Action Spotting labels, pinned at commit `325bd4c5…`; 9 matches, 18 halves, 9,928 windows after an off-pitch masking rule; the video start offset is aligned per half, and zero shift is supported by a check on two halves.
3. **Models:** Controlled baseline spectrum $B_0$ (floor), $B_1$ (ResNet-18 visual), $B_2$ (state tracking), $B_3$ (multimodal fusion), $B_4$ (flat relations), $B_5$ (attention relations); shared ~1.5M-parameter spine; 5-fold grouped CV + $n=9$ leave-one-out diagnostic.
4. **Core Discoveries:**
   - *Modality use:* Removing the video costs 15.6% mAP10, but replacing it with a nearby window's video costs only 0.8%; replacing the game state costs 14.3%. Video works as general scene context; the moment-specific information comes from the game state.
   - *Relation encoding:* The 5-fold ceiling is p = 0.0625; in a separate 9-fold leave-one-match-out experiment with matched normalization, B4 is significantly worse than B3 (t-test p = 0.0191) and than B5 (p = 0.0119); B3 vs B5 is not significant. The mechanism is not isolated.
   - *Relation-Branch Dropout:* Relation-branch dropout at rate 0.4 improves B4 on 8 of 9 held-out matches (0.1229 → 0.1374 mAP10, paired t p = 0.028, exact Wilcoxon p = 0.055) and brings it to the level of B3 and B5, not above.
5. **Status:** Manuscript & Defense Locked (2026-11-06). Full East Delta University LaTeX thesis (`main_edu.tex`), 8-page conference draft (`conference_paper.tex`), and interactive defense suite (`defense_presentation.html`, `mock_defense_simulator.html`) completed and packaged into one-click Overleaf ZIPs.

## Read in this order

1. [[CURRENT_STATE]] — what is confirmed, locked, and packaged today.
2. [[10_writing/THESIS_AND_PAPER_STATUS]] — the full thesis writing package, East Delta University template (`main_edu.tex`), and Overleaf ZIP.
3. [[11_publication/PUBLICATION_STATUS]] — 8-page camera-ready conference paper (`conference_paper.tex`) and venue roadmap.
4. [[12_defense/DEFENSE_STATUS]] — the complete defense suite: interactive slides (`defense_presentation.html`), examiner simulator (`mock_defense_simulator.html`), and 20-minute spoken rehearsal script (`DEFENSE_REHEARSAL_SCRIPT.md`).
5. [[29_results_and_evidence/RESULTS_INDEX]] — the verified empirical numbers.
6. [[31_defensibility_and_positioning/DEFENSIBILITY_VERDICT]] and [[31_defensibility_and_positioning/CLAIM_WORDING_RULES]].
7. [[30_failures_and_fixes/FAILURES_INDEX]] — caught bugs and architectural fixes.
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
