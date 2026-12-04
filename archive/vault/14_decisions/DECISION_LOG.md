Thesis Decision Log

Decision 1 — Backend + AI balance

Chosen: - approximately 60% coding - approximately 40% research

Reason: The team wants to transition toward AI while leveraging existing
backend strength.

Decision 2 — Compute

Constraint: No local GPU.

Allowed: - university-access Colab - Kaggle - free cloud GPU/TPU
resources where available.

Implication: Avoid end-to-end heavy video/VLM training.

Decision 3 — Dataset policy

Chosen: Public/free datasets only.

No private data.

Decision 4 — Publication target

Chosen: Realistic Scopus-indexed publication potential.

Q2 is an aspiration, not a guarantee.

Decision 5 — Research depth

Chosen: Medium research depth.

Comfortable with: - deep learning papers, - attention, - Transformers, -
loss functions, - evaluation.

Avoid: - heavy theoretical derivations.

Decision 6 — Domain preference

Preferred: Football Video Understanding.

Secondary: Satellite Vision / Remote Sensing.

General: Computer Vision / Multimodal AI.

Decision 7 — Current leading direction

Chosen provisionally: SoccerNet → Player-Centric Ball Action Spotting
(PCBAS).

Reason: Best intersection of: - football interest, - modern CV
research, - public benchmark ecosystem, - backend opportunity, -
structured-feature compute feasibility, - portfolio value.

Decision 8 — Standard Action Spotting

Not preferred as final research direction.

Reason: Compute is excellent, but the task is mature and novelty is
harder.

Decision 9 — Ball Action Anticipation

Interesting but risky.

Reason: prediction is difficult and scores may be low; practical
demonstration is harder.

Decision 10 — Soccer VQA

Interesting but compute/scope risk is higher.

Decision 11 — Heavy end-to-end vision architecture

Rejected for current timeline/compute.

Decision 12 — Current candidate gaps

Priority: 1. Player-ID/tracking-drop recovery 2. Tactical context/priors
3. Audio-visual continuity

These remain hypotheses until literature validation.

Critical unresolved decisions

-   exact final dataset release/version,
-   exact PCBAS benchmark definition,
-   exact baseline to reproduce,
-   exact multimodal inputs available publicly,
-   validated research gap,
-   final research question,
-   publication venue.

Current project status

Research exploration / validation stage. Topic is not finally locked.

Decision 13 — Football-only search scope

Chosen: keep active topic search within football. See
[[14_decisions/2026-08-10 - Football Scope Locked]].

Decision 14 — Multimodality is preferred, not mandatory

Chosen: meaningful multimodal work receives preference, but stronger
unimodal football CV research may win. See [[14_decisions/2026-08-10 - Multimodality Is Preference Not Requirement]].

Decision 15 — Research compute may expand modestly

Chosen: modest paid Colab compute may be used if necessary. This does
not remove the large-video feasibility constraint. See
[[14_decisions/2026-08-10 - Research Compute Expanded Deployment Still Free]].

Decision 16 — Deployment recurring cost must be zero

Chosen: do not depend on paid hosting, inference, databases, object
storage, or persistent GPU services. Raw video should not require
permanent server-side storage. See
[[01_goals_constraints/constraints/Zero Cost Deployment]].

Decision 17 — Dataset access preference

Chosen: direct free download preferred, free request-based academic
access acceptable with timing safety and fallback. See
[[14_decisions/2026-08-10 - Dataset Access Preference]].

Decision 18 — Annotation ceiling

Chosen: approximately 100 to 150 manual annotations maximum. See
[[14_decisions/2026-08-10 - Annotation Ceiling]].

Decision 19 — Effective execution capacity

Plan around two continuously active members even though the formal team
has three. See [[01_goals_constraints/constraints/Team Capacity]].

Decision 20 — Candidate title strategy

The instructor allows multiple candidate titles. Prepare a small
evidence-backed set within two days rather than force an early final
lock. See [[14_decisions/2026-08-10 - Candidate Title Strategy]].

Decision 21 — Generic football RAG rejected

Generic natural-language RAG over football data is not sufficiently
novel after verification of SoccerRAG. See
[[07_topic_selection/rejections/Generic Football RAG]].

Decision 22 — Exact thirty-second gameplay prediction rejected as current framing

Use short-horizon or coarse future targets instead. See
[[07_topic_selection/rejections/Exact 30 Second Future Prediction]].

Decision 23 — Broad PCBAS tactical-context gap downgraded

Recent verified work already uses tactical and graph context. See
[[07_topic_selection/downgraded/PCBAS Generic Tactical Context]].

Decisions added 2026-08-12

1.  [[14_decisions/2026-08-12 - Candidate 01 Narrowed to Relation Aware Multimodal BAA]]
2.  [[14_decisions/2026-08-12 - SoccerTrack v2 Primary Feasibility Dataset]]
3.  [[14_decisions/2026-08-12 - BAA Benchmark Protocol 30s to 5s]]
4.  [[14_decisions/2026-08-12 - Raw 4K End to End Training Rejected]]
5.  [[14_decisions/2026-08-12 - External AI Helper Strategy]]
6.  [[14_decisions/2026-08-12 - Strategic Related Work and Proposal Sprint]]

2026-08-14 - Candidate 01 survives full re-verification

Core novelty is now the empirical value of explicit player game state
for future BAA. Relation-aware modeling is a controlled method study,
not the main invention. Exact dataset counts and folds remain gated on
canonical release/alignment validation. See
[[../19_verification/FULL_EVIDENCE_REVERIFICATION_2026-08-14]].

2026-08-14 - Primary title and feasibility-first execution

Primary title selected: Evaluating Game-State Fusion for Short-Horizon
Ball Action Anticipation in Football. Full-scale paid compute is gated
by a 10-minute raw-to-prediction pilot. Raw 4K/GSR are processed once
into compact features; normal training operates on those features. See
[[../20_system_architecture/FEASIBILITY_PILOT_PLAN]].

2026-08-20 - Feasibility pilot executed, GO decision issued

The previously planned feasibility pilot was run on representative
match 117093. Result: GO, with strict scope control. A real
RGB/GSR one-second presentation-offset defect was found and resolved
via timestamp-based alignment rather than raw frame-index equality.
See [[2026-08-20 - Feasibility Pilot GO Decision]] and
[[2026-08-20 - Timestamp Based RGB GSR Alignment Rule]].

2026-09-10 - Match 132831 formally excluded, with sourced evidence

The vague "documented correction issue" caveat carried since Release 03
now has full sourced detail: two swapped calibration keypoints in the
upstream SoccerTrack v2 repository produced ~1260.95px RMS error
(vs. ~18.07px corrected), and this match's GSR was generated from the
faulty calibration and has not been regenerated. Decision: exclude
match 132831 from the ten-match extension, the experiment protocol, and
any evaluation-variance planning until a corrected GSR revision is
verified. Effective usable match count is 8, not 9, pending that fix.
See [[../22_feasibility/MATCH_132831_CALIBRATION_DEFECT]].

------------------------------------------------------------------------

# Decision Log — Release 06 Addition

| Date | Decision | Full record |
|---|---|---|
| 2026-09-14 | Gate H and Gate E pre-task protocol established | [[14_decisions/2026-09-14 - Gate H and Gate E Pre-Task Protocol Established]] |
| 2026-09-14 | Four-notebook pipeline split (N1-N4 + shared common.py) | [[14_decisions/2026-09-14 - Four Notebook Pipeline Split]] |
| 2026-09-15 | Gate H resolved — CPU-only feasible for acquisition/validation stage | [[14_decisions/2026-09-15 - Gate H Resolved CPU Only Feasible]] |
| 2026-09-16/17 | Gate E extension run across ten matches — offset not universal, new tail-loss defect found | [[14_decisions/2026-09-16 - Gate E Extension Run Across Ten Matches]] |

## Scope note

No decision entry from N1's actual execution (including the specific
132877 quarantine decision, made 2026-09-22 during N1) is included
here. That belongs to the future N1-N5 release.

------------------------------------------------------------------------

# Decision Log — Release 07 Addition

Release 07 covers N1 through N4 as executed (2026-09-22 to 2026-10-14). One
atomic note per decision; reasoning, alternatives and consequences are in each
note.

| Date | Decision | Full record |
|---|---|---|
| 2026-09-22 | Quarantine all of 132877 in N1 (later reversed on v1.2) | [[14_decisions/2026-09-22 - Match 132877 Quarantined In N1]] |
| 2026-09-22 | N2 locked: 5 FPS, ResNet-18, 512-d, FP16 | [[14_decisions/2026-09-22 - N2 Visual Feature Spec Locked]] |
| 2026-09-23 | MOT boxes not used as input | [[14_decisions/2026-09-23 - MOT Boxes Not Used As Input]] |
| 2026-09-24 | D1 separate v1.2 track | [[14_decisions/2026-09-24 - D1 Separate v1.2 Track]] |
| 2026-09-24 | D2 adopt the v1.2 clock | [[14_decisions/2026-09-24 - D2 Adopt v1.2 Clock]] |
| 2026-09-24 | D3 reuse N2 features by row index | [[14_decisions/2026-09-24 - D3 Reuse N2 Features By Row Index]] |
| 2026-09-24 | D4 ball track excluded from inputs | [[14_decisions/2026-09-24 - D4 Ball Track Excluded From Inputs]] |
| 2026-09-24 | D5 off-pitch rule R4 | [[14_decisions/2026-09-24 - D5 Off-Pitch Rule R4]] |
| 2026-09-24 | D6 10-class primary, 9-class secondary | [[14_decisions/2026-09-24 - D6 Ten Class Primary Nine Class Secondary]] |
| 2026-09-24 | D9 clean data before N3 | [[14_decisions/2026-09-24 - D9 Clean Data Before N3]] |
| 2026-09-29 | Held matches: exclude 132831, release 132877 (Option B, post hoc T4b disclosed) | [[14_decisions/2026-09-29 - Held Matches Option B]] |
| 2026-09-30 | All six variants required | [[14_decisions/2026-09-30 - All Six Variants Required]] |
| 2026-09-30 | 5-fold grouped CV | [[14_decisions/2026-09-30 - Five Fold Grouped Cross Validation]] |
| 2026-09-30 | sqrt-inverse class weights, 10x cap | [[14_decisions/2026-09-30 - Class Weights Sqrt Inverse Capped 10x]] |
| 2026-10-01 | One config-driven model class | [[14_decisions/2026-10-01 - One Config Driven Model Class]] |
| 2026-10-01 | Keep capacity small | [[14_decisions/2026-10-01 - Keep Model Capacity Small]] |
| 2026-10-01/02 | Early stopping on raw validation loss | [[14_decisions/2026-10-01 - Early Stopping On Raw Validation Loss]] |
| 2026-10-01 | Build order by RQ dependency | [[14_decisions/2026-10-01 - Build Order Follows RQ Dependency]] |
| 2026-10-01 | Scope cuts (dual mAP, no ablations, one-variant demo) | [[14_decisions/2026-10-01 - Thesis Scope Cuts]] |
| 2026-10-01 | Velocity and relation feature spec (S_MAX 35) | [[14_decisions/2026-10-01 - Relation And Velocity Feature Spec]] |
| 2026-10-01 | Equal matching costs, learned uncertainty loss weights | [[14_decisions/2026-10-01 - Matching Costs And Uncertainty Loss Weighting]] |
| 2026-10-01 | Official scorer as labelled reference only | [[14_decisions/2026-10-01 - Official Scorer As Labelled Reference Only]] |
| 2026-10-14 | Vault link repair approved ("fix mechanically, log it"); vault holds evidence, not binary result files | [[32_provenance_and_governance/VAULT_LINK_REPAIR_2026-10-14]] |
| 2026-10-14 | Release 07 packaged as one release covering N1–N4 | [[VERSION_BRIEF]] |

## Not decided (recorded so nobody assumes otherwise)

Literature-note proposals (test-time ablation, extra seeds, leave-one-match-
out) and protocol v3 for the scheduled sync task have no recorded approval.
See [[31_defensibility_and_positioning/OPEN_ITEMS]].

------------------------------------------------------------------------

# Decision Log — Vault Reconciliation Addition (2026-10-27)

| Date | Decision | Full record |
|---|---|---|
| 2026-10-27 | Recover the orphaned `.claude/` ECC capability layer and `AUDIT_FIX_LOG.md` from the local `master` branch onto `main` | [[14_decisions/2026-10-27 - Recover ECC Capability Layer From Orphaned Master Branch]] |
| 2026-09-12 (recorded 2026-10-27) | Hard stop-condition on any run-time anomaly — stop and ask, never "note and continue" | [[00_project_governance/PROJECT_RULES]] Update 2026-09-12 |
| 2026-09-13 (recovered 2026-10-27) | Publication Feasibility Critique — workshop-tier verdict, Gate H/compute-cost gap flagged | [[PUBLICATION_FEASIBILITY_CRITIQUE_2026-09-13]] |

------------------------------------------------------------------------

# Decision Log — B2–B5 Retrain Addition (2026-11-01)

| Date | Decision | Full record |
|---|---|---|
| 2026-10-23 (applied 2026-11-01) | Add real z-score normalization to position/velocity/relation inputs, which previously had none | [[14_decisions/2026-10-23 - Apply Z-Score Normalization To State And Relation Inputs]] |
| 2026-10-31/2026-11-01 | No claim about B4/B5's post-fix regression vs. B3 is defensible yet, in either direction — researcher's direct correction | [[14_decisions/2026-11-01 - No Defensible Claim On B4-B5 Relations Regression Yet]] |
| 2026-11-07 | Thesis title changed to "State Over Pixels: Efficient Kinematic Bottlenecks..." (superseded 2026-11-08) | [[14_decisions/2026-11-07 - Thesis Title Changed To State Over Pixels]] |
| 2026-11-08 | RQs reframed to three diagnostic RQs; raw-verified task facts recorded (wording superseded same day) | [[14_decisions/2026-11-08 - Research Questions Reframed To Three Diagnostic RQs]] |
| 2026-11-08 | **Final title locked:** "State Over Pixels? Data Pitfalls, Modality Use and Relation Encoding for Ball Action Anticipation in Football"; RQ1 data pitfalls, RQ2 modality use, RQ3 relation encoding, with answers | [[14_decisions/2026-11-08 - Final Title And Research Questions]] |
| 2026-11-09 | Results chapter (Ch. 4) structured by RQ with 8 charts and 8 tables; claim wording fixed (no stable ranking below B2, no significant 5-fold or match-level pair, dropout = parity) | [[14_decisions/2026-11-09 - Results Chapter Structure And Claim Wording]] |
| 2026-11-09 | Future Work section added to Ch. 5 (10 open items, 10 fps subsection); verified that the "10 fps" features are really 12.5 fps (every 2nd frame of 25 fps video) | [[14_decisions/2026-11-09 - Future Work Section And 10fps Feature Facts]] |
| 2026-11-09 | Abstract, appendix (A.1–A.5) and acknowledgments written; Chapter 3 normalization statement corrected (run 1 had raw inputs) | [[14_decisions/2026-11-09 - Abstract Appendix And Acknowledgments]] |
| 2026-11-09 | Intro timing and 132831 figures, methodology fold figure; 132831 defect reworded as maintainer-documented | [[14_decisions/2026-11-09 - Dataset Timing Figures Folds And 132831 Wording]] |
| 2026-11-09 | All 21 report figures precompiled as PDFs (Overleaf timeout); forest-plot label order bug fixed | [[14_decisions/2026-11-09 - Figures Precompiled As PDFs For Overleaf]] |
| 2026-11-11 | Title changed to "Positions Over Pixels? What a Fused Model Uses to Anticipate Football Actions"; Karki et al. (2511.12606) added as Sec. 2.3 and gap row; framing centred on anticipation and fusion | [[14_decisions/2026-11-11 - Title Changed To Positions Over Pixels And Anticipation Framing]] |
| 2026-11-12 | Defense deck: style follows the Kienzle et al. CVsports 2025 deck (Arial, green #489324, page and date bottom left), official EDU wordmark (Wikimedia, transparent) on cover and stacked in the footer, 15 slides in 6 speaker turns, defense date 15 Nov 2026 | [[14_decisions/2026-11-12 - Defense Deck Style And Speaker Plan]] |
| 2026-11-12 | Ch. 3 YOLOv8 audit sentence widened from one half (41%) to the six halves with result files (20 to 46% in five, 5% in the night half of 117092); night image added to slide 13 | [[14_decisions/2026-11-12 - Defense Deck Style And Speaker Plan]] |
| 2026-11-16 | Final report audit: both literature review figures removed (journal version), all 30 references checked against publisher pages (YOLOv8 title and author order fixed, FUTR/Kendall/Pech-Pacheco pages and five DOIs added), every number re-checked against 29_results_and_evidence, missing overlay and logo images added to the zip; 78-page build clean | [[14_decisions/2026-11-16 - Final Report Audit Lit Review Figures Removed And References Verified]] |
