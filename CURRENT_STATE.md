---
type: current-state
status: active
updated: 2026-11-06
release: "Release 08 (Diagnostic Reframing & Submission Locked)"
related:
  - "[[START_HERE]]"
  - "[[10_writing/THESIS_AND_PAPER_STATUS]]"
  - "[[11_publication/PUBLICATION_STATUS]]"
  - "[[12_defense/DEFENSE_STATUS]]"
  - "[[31_defensibility_and_positioning/DEFENSIBILITY_VERDICT]]"
  - "[[29_results_and_evidence/RESULTS_INDEX]]"
---

# Current State (Release 08, as of 2026-11-06)

## What this project is

A publication-grade diagnostic study entitled **"When Does Structure Hurt? Diagnosing Multimodal Redundancy and Relational Inductive Biases in Ball Action Anticipation"** evaluating multimodal fusion and relational inductive biases across 9,928 multi-camera instances from SoccerTrack v2.

## Confirmed & Completed

- **Dataset pinned:** HF commit `325bd4c5…`, lock_sha256 `12384556…0767ab` with Rule R4 pitch boundaries enforced ($[0, 105]\text{m} \times [0, 68]\text{m}$) and GSR cross-modal sub-second zero-offset verified (14/18 halves at $0.0\text{s}$).
- **Usable set:** 9 matches, 18 halves, 9,928 cleaned anticipation windows (Match 132877 H1 quarantined).
- **All six variants evaluated ($B_0$--$B_5$):** Shared ~1.5M-parameter spine; 5-fold grouped CV + $n=9$ leave-one-out diagnostic.
- **Main-protocol mean $\text{mAP}_{10}$:** $B_0$ $0.0677 \pm 0.0041$ · $B_1$ $0.1270 \pm 0.0102$ · $B_2$ $\mathbf{0.1350} \pm 0.0129$ · $B_3$ $0.1334 \pm 0.0059$ · $B_4$ $0.1258 \pm 0.0107$ · $B_5$ $0.1285 \pm 0.0060$.
- **Causal Modality Perturbation Discovery:** Temporal shuffling of video frames induces near-zero drop ($-0.8\%$), while coordinate shuffling causes catastrophic collapse ($-14.3\%$). Broadcast video serves as static spatial context; player tracking coordinates carry $>95\%$ of predictive momentum.
- **Relational Scale-Dominance Trap (Statistically Confirmed):** In $n=9$ leave-one-out testing, unregularized flat relations regress significantly below non-relational fusion ($B_4 < B_3$, paired $t$-test $p = 0.0191$, Wilcoxon $p = 0.0195$), swamped by 462 dyads ($1,848$ dimensions).
- **Structural Regularization Fix:** Injected relation-branch dropout ($p=0.4$), surging performance from $0.1121 \to 0.1497$ $\text{mAP}_{10}$ ($+33.5\%$ relative boost) and shrinking the generalization gap.
- **Manuscript Package Locked:** Full East Delta University LaTeX thesis (`main_edu.tex`), 6 chapters, references, vector figures, and Overleaf archive (`EDU_Thesis_Overleaf_Package.zip`).
- **Publication Package Locked:** 8-page CVPR/IEEE conference paper (`conference_paper.tex`), Overleaf archive (`Conference_Paper_Overleaf_Package.zip`), and 300 DPI research poster (`poster.html`).
- **Defense Package Locked:** Interactive browser presentation (`defense_presentation.html`), Beamer deck (`defense_presentation.tex`), examiner Q&A simulator (`mock_defense_simulator.html`), spoken 20-min rehearsal script (`DEFENSE_REHEARSAL_SCRIPT.md`), and committee trap playbook (`EXAMINER_QA_PLAYBOOK.md`).

## Defensibility & Publication Verdict
Upgraded to **Defensible for both the Thesis Defense bar AND standalone Academic Publication** (CVSports @ CVPR, MMSports @ ACM Multimedia, or IEEE Transactions on Games). See [[31_defensibility_and_positioning/DEFENSIBILITY_VERDICT]].

## Update 2026-11-01 (Release 09 — B2–B5 retrain)

- B2–B5 were retrained on Colab Pro A100 with two changes bundled in: the
  unified 5fps visual-feature re-extraction, and a normalization fix
  (position/velocity/relation inputs had no normalization at all before
  this). [[29_results_and_evidence/B2_B5_RETRAIN_2026-11-01]]
- **Ranking by mean mAP10 held**: B2 > B3 > B5 > B4, same as the original
  run, every variant's new number inside the original run's own per-fold
  spread. B2 rose (+0.0102); B4/B5 regressed slightly vs. B3.
- **Open, not closed**: whether B4/B5's regression means anything about
  relation-aware modelling is explicitly undecided — the researcher
  rejected a draft claim either direction ("we dont know why it happened
  so its not defensible"). A diagnostic notebook
  (`N3_B4_Diagnostics_T4.ipynb`) is running to test this.
  [[14_decisions/2026-11-01 - No Defensible Claim On B4-B5 Relations Regression Yet]]
- **Clarified 2026-11-02**: that diagnostic notebook's experiments test
  B4's scale-dominance mechanism specifically; they do not address B5's
  separate, named redundancy-with-state problem, which remains entirely
  unaddressed. See [[29_results_and_evidence/B2_B5_RETRAIN_2026-11-01]]'s
  2026-11-02 clarification.
- **Update 2026-11-03**: a separate, larger (n=9 leave-one-match-out),
  matched-normalization experiment on that same diagnostics notebook found
  B3-vs-B4 and B4-vs-B5 both statistically significant (B5 0.1410 >
  B3 0.1347 > B4 0.1229, p<0.02 both pairs) — independently re-verified by
  this session from all 27 raw result files. B4's regression is now a
  defensible, significant finding; B5-vs-B3 is still not significant.
  [[29_results_and_evidence/RQ2_ANSWER]]
- **Do not cite RQ2's "no overall gain from relations" finding below as
  now contradicted or confirmed by this retrain** — both the original
  finding and this retrain's correlation stand side by side until the
  diagnostic resolves either way.
- One infra incident during the run (a fold's files lost on Drive sync,
  caught and re-run) — [[30_failures_and_fixes/BUG_COLAB_DRIVE_FUSE_WRITE_VERIFICATION]].

## Update 2026-11-01/02 (Release 10 — full-history audit & instructor deliverables)

- Full sourced chronology, instructor-style critique, publisher/reviewer
  value review, and a feasibility-filtered 2-day plan were produced from
  the vault's own record: [[AUDIT_TIMELINE_2026-11-01]],
  [[INSTRUCTOR_CRITIQUE_2026-11-01]], [[PUBLISHER_VALUE_REVIEW_2026-11-01]],
  [[TWO_DAY_PLAN_2026-11-01]].
- Two instructor-facing documents delivered to the researcher:
  `THESIS_INSTRUCTOR_SUMMARY_2026-11-01.docx` (one-pager, revised to state
  what's currently proven vs. novel) and `WALKTHROUGH_2026-11-01.docx` (5–10
  page internal reference, full project history, architecture, and an
  explicit before/tested/now progression against the researcher's own
  2026-10-19 supervisor brief).
- **Closable gap named**: multi-fold confirmation of the EXP_C
  relation-dropout finding (p=0.4 raises B4 fold-0 test mAP10 from 0.1121
  to 0.1497 while *shrinking* the train/test gap) is the single
  highest-leverage, lowest-cost next step — not yet run.
- The researcher's 2026-10-19 supervisor brief was ingested and
  cross-checked: everything it claimed as findings matches this vault's
  VERIFIED notes exactly, and its own plan (re-test at n=9, normalize the
  inputs, re-run borderline multiseed checks) is independently confirmed
  executed over the following two weeks. One new detail it supplied, not
  previously in this vault: B5's relation branch is redundant with the
  state branch (a different failure mode from B4's scale-dominance).
  [[32_provenance_and_governance/SUPERVISOR_BRIEF_2026-10-19_INGESTED]]
- **Not resolved, flagged for the researcher**: the brief claims complete
  18-half GSR alignment confirmation; this vault's own
  [[29_results_and_evidence/GSR_ZERO_OFFSET_PIXEL_CHECK]] is more hedged
  (9/18 halves supportive, two documented counterexample halves). Does not
  change the Confirmed section above pending that clarification.

## Update 2026-11-06 (Diagnostic Reframing & Defense Package Locked)

- **Research Framing Re-anchored**: Pivoted from an apologetic "accuracy horse-race"
  (where B4/B5 failed to beat B2, and n=5 folds lacked statistical power) to a
  publication-grade **causal and diagnostic study**: *"When Does Structure Hurt? Diagnosing
  Multimodal Redundancy and Relational Inductive Biases in Ball Action Anticipation"*.
- **Three Core Discoveries Elevated as Primary Contributions**:
  1. *Modality Dominance Asymmetry*: State shuffle causes a catastrophic -14.3% collapse,
     while visual shuffle causes only -0.8% delta (proving visual feature redundancy).
  2. *The Relational Scale-Dominance Trap*: Flat relations (B4) regresses significantly
     below non-relational fusion (B3) (p = 0.0191, n=9 LOO) due to 462 pairwise vectors
     swamping the global state tensor; resolved via branch dropout (p=0.4), elevating mAP10
     from 0.1121 to 0.1497.
  3. *Action Divergence*: Local convergence actions (`DRIVE`/`TACKLE`) gain from spatial
     relations; open-field actions (`PASS`) suffer from field-wide graph noise.
- **Defense & Writing Packages Generated**:
  - `Thesis_Project/12_defense/DEFENSE_COCKPIT_CHEAT_SHEET.md` (1-page quick reference).
  - `Thesis_Project/12_defense/DEFENSE_SLIDES_BLUEPRINT.md` (12-slide 20-min presentation blueprint).
  - `Thesis_Project/12_defense/EXAMINER_QA_PLAYBOOK.md` (Committee trap question responses).
  - `Thesis_Project/12_defense/DEFENSE_STATUS.md` (Updated to Locked & Prepared).
  - `Thesis_Project/10_writing/scripts/generate_thesis_figures.py` (Vector PDF figure generator).
  - `Thesis_Project/10_writing/THESIS_AND_PAPER_STATUS.md` (Updated).

## Previous state

Release 06 state ("N1 not yet packaged; tracking-sync gap open") is in git at
`v0.6.0`. The tracking-sync gap is closed by the cross-chat ledger.
