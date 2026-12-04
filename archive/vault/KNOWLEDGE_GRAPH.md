Knowledge Graph

Active research spine

    flowchart TD
        C[[01_goals_constraints/GOALS_AND_CONSTRAINTS]] --> F[[07_topic_selection/PHASE_5_TITLE_PACKAGE]]
        L[[19_verification/PHASE_1_RELATED_WORK_LOCK]] --> N[[19_verification/PHASE_3_NOVELTY_LOCK]]
        N --> F
        D[[03_datasets/datasets/SoccerTrack v2]] --> Q[[20_system_architecture/CANONICAL_DATASET_REVISION_POLICY]]
        Q --> A[[20_system_architecture/DATA_ALIGNMENT_AND_VALIDATION_PROTOCOL]]
        A --> B[[08_experiments/BENCHMARK_PROTOCOL_LOCK]]
        B --> M[[08_experiments/PHASE_4_MODEL_AND_EXPERIMENT_MATRIX]]
        F --> M
        M --> S[[20_system_architecture/END_TO_END_DATA_SYSTEM_ARCHITECTURE]]
        S --> P[[20_system_architecture/FEASIBILITY_PILOT_PLAN]]
        P --> R[[21_proposal/PROPOSAL_ARTIFACT_INDEX]]
        P --> E[[22_feasibility/FEASIBILITY_STUDY_REPORT]]
        E --> BC[[22_feasibility/BAA_BENCHMARK_CONSTRUCTION]]
        E --> SY[[22_feasibility/BAS_GSR_RGB_SYNCHRONIZATION_FINDINGS]]
        E --> GO[[14_decisions/2026-08-20 - Feasibility Pilot GO Decision]]
        E --> RS[[22_feasibility/FEASIBILITY_REPLICATION_STATUS]]
        RS --> EP[[23_experiment_framework/EXPERIMENT_PROTOCOL]]
        EP --> M

Evidence spine

-   [[04_literature/sources/SOURCE - FAANTRA 2025]]
-   [[04_literature/sources/SOURCE - SoccerNet Challenges 2026]]
-   [[04_literature/sources/SOURCE - Ochin Game State Action Detection 2025]]
-   [[04_literature/sources/SOURCE - Beyond Pixels 2025]]
-   [[04_literature/sources/SOURCE - FOOTPASS 2025]]
-   [[04_literature/sources/SOURCE - SoccerTrack v2 2025]]
-   [[15_ai_configuration/research_runs/PR 005 - Claude Final Evidence Lock]]
-   [[19_verification/FULL_EVIDENCE_REVERIFICATION_2026-08-14]]

Dataset and benchmark spine

-   [[03_datasets/analysis/SoccerTrack v2 BAS Statistical Audit]]
-   [[03_datasets/analysis/SoccerTrack v2 GSR Practical Handling]]
-   [[20_system_architecture/CANONICAL_DATASET_REVISION_POLICY]]
-   [[20_system_architecture/GSR_STREAMING_AND_COMPRESSION_PIPELINE]]
-   [[20_system_architecture/VISUAL_FEATURE_EXTRACTION_PIPELINE]]
-   [[20_system_architecture/DATA_ALIGNMENT_AND_VALIDATION_PROTOCOL]]
-   [[08_experiments/BENCHMARK_PROTOCOL_LOCK]]

Experiment and execution spine

-   [[08_experiments/PHASE_4_MODEL_AND_EXPERIMENT_MATRIX]]
-   [[20_system_architecture/COMPUTE_BUDGET_AND_STOP_RULES]]
-   [[20_system_architecture/FEASIBILITY_PILOT_PLAN]]
-   [[20_system_architecture/DEPLOYMENT_ARCHITECTURE]]
-   [[13_execution/ONE_MONTH_EXECUTION]]

Historical branches preserved

-   [[05_direction/PCBAS_STATE]]
-   [[07_topic_selection/candidates/Candidate 02 - Tactical Spatiotemporal Retrieval]]
-   [[07_topic_selection/candidates/Candidate 03 - Tactical State Forecasting]]
-   [[07_topic_selection/downgraded/PCBAS Generic Tactical Context]]
-   [[07_topic_selection/rejections/Generic Football RAG]]

Version provenance

See [[18_version_history/VERSION_HISTORY]],
[[16_session_history/SESSION_LOG]], and [[14_decisions/DECISION_LOG]].

Proposal draft: [[21_proposal/PROPOSAL_DRAFT]].

------------------------------------------------------------------------

## Release 07 spine (added 2026-10-14)

    flowchart TD
        EP[[23_experiment_framework/EXPERIMENT_PROTOCOL]] --> DP[[27_data_pipeline_execution/DATA_PIPELINE_INDEX]]
        DP --> DR[[27_data_pipeline_execution/DATASET_RELEASE_DRIFT_V10_TO_V12]]
        DR --> RL[[27_data_pipeline_execution/V12_RELEASE_LOCK]]
        RL --> HT[[27_data_pipeline_execution/HELD_MATCH_TEST_T1_T6]]
        HT --> OB[[14_decisions/2026-09-29 - Held Matches Option B]]
        OB --> D9[[27_data_pipeline_execution/D9_PREPROCESSING_RUN]]
        D9 --> PF[[28_model_training/N3_PREFLIGHT]]
        PF --> AR[[28_model_training/B0_B5_ARCHITECTURE]]
        AR --> RS[[29_results_and_evidence/B0_B5_MAIN_PROTOCOL_RESULTS]]
        RS --> Q1[[29_results_and_evidence/RQ1_ANSWER]]
        RS --> Q2[[29_results_and_evidence/RQ2_ANSWER]]
        Q1 --> LIM[[31_defensibility_and_positioning/LIMITATIONS_REGISTER]]
        Q2 --> LIM

Release 07 hubs

-   [[START_HERE]]
-   [[27_data_pipeline_execution/DATA_PIPELINE_INDEX]]
-   [[28_model_training/MODEL_TRAINING_INDEX]]
-   [[29_results_and_evidence/RESULTS_INDEX]]
-   [[30_failures_and_fixes/FAILURES_INDEX]]
-   [[31_defensibility_and_positioning/DEFENSIBILITY_INDEX]]
-   [[32_provenance_and_governance/PROVENANCE_INDEX]]
-   [[docs/diagrams/knowledge_graph/release_07_reasoning_chain_r07]]

------------------------------------------------------------------------

## Release 08 spine (added 2026-11-01) — post-release verification and Desktop bridge

Everything below sits downstream of the Release 07 results spine above; it
verifies and extends those results, it does not replace them.

    flowchart TD
        RS[[29_results_and_evidence/B0_B5_MAIN_PROTOCOL_RESULTS]] --> PS[[29_results_and_evidence/PAIRWISE_SIGNIFICANCE]]
        PS --> MS9[[29_results_and_evidence/MATCH_LEVEL_SIGNIFICANCE_N9]]
        RS --> CAP[[29_results_and_evidence/CAUSAL_ABLATION_PROBES]]
        CAP --> ETD[[29_results_and_evidence/ERROR_TAXONOMY_PASS_DRIVE]]
        RS --> TTG[[29_results_and_evidence/TRAIN_TEST_GENERALIZATION_GAP]]
        RS --> BCP[[29_results_and_evidence/BACKBONE_CHOICE_PROBE]]
        MS9 --> Q1[[29_results_and_evidence/RQ1_ANSWER]]
        MS9 --> Q2[[29_results_and_evidence/RQ2_ANSWER]]
        SSM[[32_provenance_and_governance/SOURCE_STORES_MAP]] --> CSP[[32_provenance_and_governance/CROSS_CHAT_SYNC_PROTOCOL]]
        CSP --> CSB[[32_provenance_and_governance/CLAUDE_SYNC_BACKFILL_2026-10-28]]
        CSB --> BCP
        CSB --> GZ[[29_results_and_evidence/GSR_ZERO_OFFSET_PIXEL_CHECK]]
        GT[[04_literature/sources/SOURCE - GTATrack 2026]] --> CSB

Release 08 hubs

-   [[29_results_and_evidence/RESULTS_INDEX]] — now also indexes
    MATCH_LEVEL_SIGNIFICANCE_N9, CAUSAL_ABLATION_PROBES,
    ERROR_TAXONOMY_PASS_DRIVE, TRAIN_TEST_GENERALIZATION_GAP,
    BACKBONE_CHOICE_PROBE
-   [[32_provenance_and_governance/CLAUDE_SYNC_BACKFILL_2026-10-28]] — the
    single entry point for everything the claude.ai Desktop Project side
    knows that this vault didn't before 2026-10-28
-   [[00_project_governance/MASTER_STATE_2026-10-28]] — pointer stub into
    the hub above (kept, not deleted, so old links still resolve)

What this spine answers that Release 07's didn't: whether the B0–B5
headline numbers survive independent re-verification (yes, exactly, for
every number checked), whether the significance result holds at the
stronger n = 9 match level (same verdict, still not significant), and
where this vault's blind spot was (the claude.ai Desktop Project's own
record, now bridged via `claude_sync/` on Drive).

------------------------------------------------------------------------

## Release 09 spine (added 2026-11-01) — the B2–B5 retrain and its open question

    flowchart TD
        RS[[29_results_and_evidence/B0_B5_MAIN_PROTOCOL_RESULTS]] --> RT[[29_results_and_evidence/B2_B5_RETRAIN_2026-11-01]]
        D23[[14_decisions/2026-10-23 - Apply Z-Score Normalization To State And Relation Inputs]] --> RT
        RT --> BN[[30_failures_and_fixes/BUG_NO_NORMALIZATION_STATE_RELATION_SCALE]]
        RT --> BS[[30_failures_and_fixes/BUG_COLAB_DRIVE_FUSE_WRITE_VERIFICATION]]
        RT --> D11[[14_decisions/2026-11-01 - No Defensible Claim On B4-B5 Relations Regression Yet]]
        D11 --> Q2[[29_results_and_evidence/RQ2_ANSWER]]
        CSB[[32_provenance_and_governance/CLAUDE_SYNC_BACKFILL_2026-10-28]] --> RT

Release 09 hubs

-   [[29_results_and_evidence/B2_B5_RETRAIN_2026-11-01]] — the retrain
    itself: per-fold numbers, task-weight shift, fusion-contribution
    shift, and the open diagnostic status
-   [[14_decisions/2026-11-01 - No Defensible Claim On B4-B5 Relations Regression Yet]]
    — the standing instruction that overrides any premature reading of
    the above
-   [[CURRENT_STATE]] — now carries a dated update section for this
    release

What this spine answers that Release 08's didn't: whether the original
B0–B5 ranking survives a second, independent retrain on fixed inputs (yes,
same ranking, every delta within the original run's noise), what was
actually wrong with the input pipeline before (no normalization existed
for state/relation channels), and — explicitly — what is *not* yet
answered (whether relation-aware modelling's apparent regression after the
fix means anything, which stays open pending a running diagnostic
notebook).

------------------------------------------------------------------------

## Release 10 spine (added 2026-11-01/02) — full-history audit and instructor deliverables

    flowchart TD
        RT[[29_results_and_evidence/B2_B5_RETRAIN_2026-11-01]] --> AT[[AUDIT_TIMELINE_2026-11-01]]
        AT --> IC[[INSTRUCTOR_CRITIQUE_2026-11-01]]
        IC --> PVR[[PUBLISHER_VALUE_REVIEW_2026-11-01]]
        IC --> TDP[[TWO_DAY_PLAN_2026-11-01]]
        AT --> WT[WALKTHROUGH_2026-11-01.docx]
        AT --> IS[THESIS_INSTRUCTOR_SUMMARY_2026-11-01.docx]
        SB[[32_provenance_and_governance/SUPERVISOR_BRIEF_2026-10-19_INGESTED]] --> WT

Release 10 hubs

-   [[AUDIT_TIMELINE_2026-11-01]] — full sourced chronology, topic selection
    (2026-08-10) through the fold-0 diagnostics screening grid (2026-11-01)
-   [[INSTRUCTOR_CRITIQUE_2026-11-01]] — supervisor-style critique per major
    decision, plus the closable-gap verdict (multi-fold confirmation of the
    EXP_C relation-dropout finding)
-   [[PUBLISHER_VALUE_REVIEW_2026-11-01]] — peer-reviewer-style assessment
-   [[TWO_DAY_PLAN_2026-11-01]] — feasibility-filtered next-action plan
-   `WALKTHROUGH_2026-11-01.docx` / `THESIS_INSTRUCTOR_SUMMARY_2026-11-01.docx`
    — instructor-facing documents built from the above (not vault markdown,
    not wikilink-resolvable; delivered to the researcher directly)
-   [[32_provenance_and_governance/SUPERVISOR_BRIEF_2026-10-19_INGESTED]] —
    cross-check of the researcher's own 2026-10-19 supervisor brief against
    this vault's VERIFIED record; surfaces the B5 relation-branch redundancy
    detail and the still-unresolved GSR 18-half alignment discrepancy

What this spine answers that Release 09's didn't: the full defensible
history in one chronological document, an instructor-grade critique of
every major decision with a named closable gap, whether the project's
current results carry any publisher/reviewer value as-is, and a concrete
next two days of work — plus independent confirmation that the 2026-10-19
supervisor brief's own plan (re-test at n=9, normalize the inputs, re-run
borderline multiseed checks) was in fact executed, item for item, over the
following two weeks.

------------------------------------------------------------------------

## Release 11 spine (added 2026-11-07) — Diagnostic Reframing, Overleaf LaTeX Design, and Master Defense

This spine operationalizes the final scientific reframing, links core methodological decisions, and integrates the production Overleaf thesis package.

    flowchart TD
        RS[[29_results_and_evidence/B0_B5_MAIN_PROTOCOL_RESULTS]] --> D6[[14_decisions/2026-09-24 - D6 Ten Class Primary Nine Class Secondary]]
        D6 --> DM[Dual Metric: mAP10 vs. mAP9]
        RS --> A100[[29_results_and_evidence/B2_B5_RETRAIN_2026-11-01]]
        A100 --> ZNORM[[14_decisions/2026-10-23 - Apply Z-Score Normalization To State And Relation Inputs]]
        RS --> REG[Relational Regularization: Branch Dropout p=0.4]
        REG --> RESCUE[Fold-0: 0.1121 to 0.1497 mAP10]
        RESCUE --> LOMO9[[29_results_and_evidence/MATCH_LEVEL_SIGNIFICANCE_N9]]
        LOMO9 --> SIG[Statistical Separation p < 0.02]
        SIG --> FRAME[Final Title: State Over Pixels?]
        FRAME --> FTRQ[[14_decisions/2026-11-08 - Final Title And Research Questions]]
        FTRQ --> NT[[14_decisions/2026-11-11 - Title Changed To Positions Over Pixels And Anticipation Framing]]
        FRAME --> LATEX[Overleaf Master Monograph: main_edu.tex]
        LATEX --> CH1[[10_writing/latex/sections/01_introduction.tex]]
        LATEX --> CH2[[10_writing/latex/sections/02_related_work.tex]]
        LATEX --> CH3[[10_writing/latex/sections/03_methodology.tex]]
        LATEX --> CH4[[14_decisions/2026-11-09 - Results Chapter Structure And Claim Wording]]
        LATEX --> FW[[14_decisions/2026-11-09 - Future Work Section And 10fps Feature Facts]]
        LATEX --> ABS[[14_decisions/2026-11-09 - Abstract Appendix And Acknowledgments]]
        LATEX --> DSF[[14_decisions/2026-11-09 - Dataset Timing Figures Folds And 132831 Wording]]
        LATEX --> PDFF[[14_decisions/2026-11-09 - Figures Precompiled As PDFs For Overleaf]]
        PDFF --> AUDIT16[[14_decisions/2026-11-16 - Final Report Audit Lit Review Figures Removed And References Verified]]
        LATEX --> CH4[[10_writing/latex/sections/04_results_diagnostics.tex]]
        LATEX --> CH5[[10_writing/latex/sections/05_discussion_conclusion.tex]]
        LATEX --> CH6[[10_writing/latex/sections/06_appendix.tex]]
        LATEX --> OVPKG[10_writing/EDU_Thesis_Overleaf_Package.zip]
        FRAME --> DEFCOCK[[12_defense/DEFENSE_COCKPIT_CHEAT_SHEET]]
        FRAME --> DEFSLIDE[[12_defense/DEFENSE_SLIDES_BLUEPRINT]]
        DEFSLIDE --> DECK[[14_decisions/2026-11-12 - Defense Deck Style And Speaker Plan]]
        FRAME --> DEFQA[[12_defense/EXAMINER_QA_PLAYBOOK]]

### Release 11 Hubs & Deliverables

-   [[29_results_and_evidence/LOMO9_FULL_TABLE_AND_DROPOUT_PAIRED_2026-11-08]] — full 9-fold per-match table for B3/B4/B5/B4+dropout, plus the paired dropout test that was never run: +0.0145 vs B4, 8/9 folds, t p = 0.028, Wilcoxon p = 0.055, parity with B3/B5. Also records the code-verified inputs: state = pos/vel only; B5 = attention over pos/vel; B4 = pair features incl. same-team.
-   [[14_decisions/2026-11-08 - Final Title And Research Questions]] — **LOCKED 2026-11-08.** Title: *State Over Pixels? Data Pitfalls, Modality Use and Relation Encoding for Ball Action Anticipation in Football*. RQ1 data pitfalls, RQ2 modality use, RQ3 relation encoding, each with its fact-checked answer and claim limits. Supersedes the 2026-11-07 title and the earlier 2026-11-08 RQ wording.

-   **Final Paper & Thesis Working Title:**
    `State Over Pixels? Data Pitfalls, Modality Use and Relation Encoding for Ball Action Anticipation in Football`
-   [[14_decisions/2026-11-07 - Thesis Title Changed To State Over Pixels]] — this spine's title was already current here, but 15 separately-maintained publication/defense output files (announcement posts, posters, defense slides/scripts, publication status, etc.) still quoted the superseded "When Does Structure Hurt?" title, in up to 3 paraphrased variants; all 15 corrected, `CURRENT_STATE.md` flagged as protected and left for manual update.
-   [[14_decisions/2026-11-07 - Instruction Precedence And Source Of Truth Order]] — which instruction file wins on conflict, and which vault file wins when two disagree on a fact (overview/status docs rank last).
-   [[14_decisions/2026-11-07 - Opus Main Agent Haiku Worker Split]] — Opus 5.5 decides, a Haiku 5.5 `worker` agent does mechanical extraction/scraping/generation only.
-   [[14_decisions/2026-11-07 - Overleaf Report Package Structure]] — one-file-per-section Overleaf package in `10_writing/overleaf_report/`, zipped to `Work/Thesis_Report_Overleaf.zip`.
-   [[14_decisions/2026-11-07 - Central Format Lock For Report Sections]] — styles only in the layout file; section files control spacing only.
-   [[14_decisions/2026-11-08 - Research Questions Reframed To Three Diagnostic RQs]] — RQ1 modality sufficiency, RQ2 relational structure and regularization, RQ3 data and metric integrity; also records raw-verified task facts (30 s obs / 5 s horizon, 10 class names, 595 pairs, ball excluded) that `main_edu` sections still get wrong.
-   [[14_decisions/2026-09-24 - D6 Ten Class Primary Nine Class Secondary]] — 10 classes primary (`mAP10`, HEADER included), 9-class secondary (`mAP9`, HEADER excluded); confirms $B_2 > B_1$ on both metrics ($0.1350 > 0.1270$ and $0.1429 > 0.1395$).
-   [[14_decisions/2026-10-23 - Apply Z-Score Normalization To State And Relation Inputs]] — per-fold coordinate standardization verified on A100 GPU retrain ($B_2 = 0.1452$).
-   [[10_writing/THESIS_AND_PAPER_STATUS]] — active manuscript status and empirical framing overview.
-   [[10_writing/LATEX_COMPILATION_AUDIT]] — complete compilation audit (0 errors, 0 missing citations, 0 missing figures).
-   [[12_defense/DEFENSE_COCKPIT_CHEAT_SHEET]] — 1-page high-density defense cockpit reference.
-   [[12_defense/EXAMINER_QA_PLAYBOOK]] — committee trap questions and scripted defense answers.

### Overleaf Format & Exact Thesis Design Specifications

The final thesis monograph is structured strictly to match the **East Delta University (EDU) Department of Computer Science & Engineering** postgraduate thesis template, pre-packaged for instant upload to Overleaf:

1.  **Deployment Archive:**
    `Thesis_Project/10_writing/EDU_Thesis_Overleaf_Package.zip` (contains all `.tex` source files, crest images, SVG/PDF plots, and `.bib` bibliography).
2.  **Document Class & Page Geometry:**
    *   Base Class: `\documentclass[12pt, a4paper or letterpaper]{report}`
    *   Geometry: `\geometry{letterpaper, left=1.5in, right=1.0in, top=1.0in, bottom=1.0in}` (1.5" left margin strictly reserved for book binding).
    *   Typography: Times New Roman 12pt (`\usepackage{times}` / `mathptmx`).
    *   Line Spacing: 1.5 line spacing (`\onehalfspacing` via `setspace`).
3.  **Mandatory Front Matter Sequence (in `main_edu.tex`):**
    *   **Outer Hardcover Title Page:** Centered title, author credentials, degree candidacy, EDU Department of CSE, outer crest (`edu_logo.jpg`), submission month/year.
    *   **Inner Title Page:** Full institutional title with inner crest (`edu_logo_inner.png`).
    *   **Board of Examiners Approval Page:** Formatted signature table for Supervisor, External Examiner, Department Chairman, and Dean of Science & Engineering.
    *   **Declaration of Authorship:** Legal student originality statement.
    *   **Generative AI Usage Disclosure:** Detailed declaration of AI assistance tools per university academic integrity standards.
    *   **Abstract:** Structured single-paragraph summary (250–300 words).
    *   **Acknowledgments:** Personal, institutional, and supervisor recognitions.
    *   **Automated Indices:** `\tableofcontents`, `\listoffigures`, `\listoftables`.
4.  **Chapter Architecture (`10_writing/latex/sections/`):**
    *   `01_introduction.tex`: Background, Motivation (data pitfalls, modality use, relation encoding), problem formulation (30 s obs / 5 s horizon, set prediction, 10 classes), RQ1–RQ3, approach, contributions, scope and limitations, organization (rewritten 2026-11-08).
    *   `02_related_work.tex`: Sports vision taxonomy, FAANTRA/SoccerNet baselines, multimodal fusion paradigms.
    *   `03_methodology.tex`: SoccerTrack v2 pipeline, 1.0s timestamp alignment gate, $B_0$–$B_5$ mathematical formulations.
    *   `04_results_diagnostics.tex`: rewritten 2026-11-09 by RQ (see [[14_decisions/2026-11-09 - Results Chapter Structure And Claim Wording]]): summary table, RQ1 audit, 5-fold benchmark with mAP10/mAP9 and official cross-check, RQ2 remove/replace probes and player-removal curve, RQ3 9-match tests (B4 worse, p < 0.02; dropout +0.0145, t p = 0.028), robustness checks.
    *   `05_discussion_conclusion.tex`: Why coordinates outperform video, design recommendations for sports AI, and honest boundary limitations.
    *   `06_appendix.tex`: Parameter counts ($B_0$–$B_5$), hyperparameter tables, match censuses, and homography formulations.
5.  **Figures and Bibliography:**
    *   Embedded Vector Graphics: `fig1_modality_perturbation.pdf`, `fig2_dose_response.pdf`, `fig3_relational_regularization.pdf`.
    *   Citation Engine: BibTeX with `\bibliographystyle{IEEEtran}` reading `references.bib` (12 verified keys).
6.  **Direct Overleaf Import Instructions:**
    *   Log into `https://www.overleaf.com` $\rightarrow$ **New Project** $\rightarrow$ **Upload Project** $\rightarrow$ select `EDU_Thesis_Overleaf_Package.zip`.
    *   Set compiler to **pdfLaTeX** and set main document to `main_edu.tex`.
    *   Compiles cleanly with 0 errors.

### Cross-Workspace Master Links

-   Master Plain Walkthrough: `Work/WALKTHROUGH_REVISED_SIMPLIFIED.md` (not in this repository)
-   Interactive Master Guide: `Work/MASTER_THESIS_RESEARCH_GUIDE_AND_WALKTHROUGH.html` (not in this repository)
-   Publication-Ready PDF: `Work/MASTER_THESIS_RESEARCH_GUIDE_AND_WALKTHROUGH.pdf` (not in this repository)
-   Academic Framing & Defense Blueprint: `Work/RESEARCH_FRAMING_CRITIQUE_AND_DEFENSE.md` (not in this repository)
-   Venue Ranking & Acceptance Verdict: `Work/publication/possibilieties_ranking_and_verdict.md` (not in this repository)

------------------------------------------------------------------------

## Release packaging spine (added 2026-12-04)

    flowchart TD
        R07[Release 07 tag v0.7.0] --> R071[v0.7.1 corrections]
        R071 --> R08[v0.8.0] --> R09[v0.9.0] --> R10[v0.10.0] --> R11[v0.11.0]
        R11 --> D[[14_decisions/2026-12-04 - Public Release Structure v0.7.1 To v0.11.0]]
        D --> D2[[14_decisions/2026-12-04 - Dead Links Marked And Result Notes Backlinked]]
        R11 --> R111[v0.11.1 corrections] --> D3[[14_decisions/2026-12-04 - B4 Remove Video Probe Corrected And v0.11.1]]
        R11 --> R112[v0.11.2 corrections] --> D4[[14_decisions/2026-12-04 - Dropout Claim Corrected In Drafts And v0.11.2]]
        R11 --> R113[v0.11.3 corrections] --> D5[[14_decisions/2026-12-05 - Retired Wording Removed From Drafts And v0.11.3]]
        R11 --> R114[v0.11.4 corrections] --> D6[[14_decisions/2026-12-05 - Current Title And Unsupported Claims Fixed In Drafts And v0.11.4]]
        R11 --> R100[v1.0.0 planned] --> D7[[14_decisions/2026-12-05 - v1.0.0 Research Repository Requirements]] --> D8[[14_decisions/2026-12-05 - Cleaning Rules Described As The Code Ran]]
