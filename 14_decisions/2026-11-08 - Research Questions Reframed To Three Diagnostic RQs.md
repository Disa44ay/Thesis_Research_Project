---
type: decision
status: decided
date: "2026-11-08"
release: "Release 11"
decided_by: "researcher (reframing); RQ wording drafted by Claude to fit verified evidence"
evidence: "RQ wording checked against VERIFIED results; see sources"
sources:
  - "Researcher's reframed introduction draft pasted in chat, 2026-11-08"
  - "29_results_and_evidence/B0_B5_MAIN_PROTOCOL_RESULTS, CAUSAL_ABLATION_PROBES, MATCH_LEVEL_SIGNIFICANCE_N9, RQ2_ANSWER (2026-11-03 update)"
  - "Thesis_Project_v12/artifacts/n3_train/b4_diagnostics_t4/experiment_summary_fold0.csv"
  - "Thesis_Project_v12/artifacts/n3_train/b2b5_colab_retrain/results/B4_fold0_result.json (class names, tolerances 1-5 s, 12 queries)"
  - "Reports_Docs_Briefs/N1_N2_v12_independent_checks.ipynb (OBS_MS 30000, ANT_MS 5000, STRIDE_MS 5000, GRID_FPS 5)"
related:
  - "[[14_decisions/2026-11-07 - Thesis Title Changed To State Over Pixels]]"
  - "[[14_decisions/2026-11-01 - No Defensible Claim On B4-B5 Relations Regression Yet]]"
  - "[[14_decisions/2026-09-16 - Gate E Extension Run Across Ten Matches]]"
  - "[[14_decisions/2026-09-24 - D6 Ten Class Primary Nine Class Secondary]]"
  - "[[14_decisions/2026-09-24 - D4 Ball Track Excluded From Inputs]]"
  - "[[14_decisions/2026-10-01 - Relation And Velocity Feature Spec]]"
---
> **Superseded 2026-11-08 (RQ wording only):** final RQ wording and answers are in [[14_decisions/2026-11-08 - Final Title And Research Questions]]. The raw-verified fact corrections below still stand.

# Decision: research questions reframed to three diagnostic RQs

## Decision

The two original RQs ("does state help over video?", "do relations help over flat state?") are replaced by three diagnostic RQs, used in `10_writing/overleaf_report/chapters/01_introduction.tex`:

- **RQ1, modality sufficiency:** Can compact player game state match or replace frozen video features for ball action anticipation, and which parts of each input does a fused model actually use?
- **RQ2, relational structure and regularization:** Under what conditions does explicit pairwise relation modelling perform worse than flat player states, and can regularizing the relation branch recover the loss?
- **RQ3, data and metric integrity:** Which alignment and data-quality defects in SoccerTrack v2 affect a combined video and game-state pipeline, and how stable are model rankings when the rare HEADER class is included or excluded?

## Why this wording and not the pasted draft's

The researcher's draft RQs were adopted in structure, but reworded where they presupposed answers the evidence does not give:

- Draft RQ1 asked whether kinematics are an "optimal bottleneck at a fraction of the compute cost". No compute measurement exists in the vault, and trained parameter counts are nearly equal (B1 1,410,191 vs B2 1,349,967). "Optimal" and "<5% compute" are unsupported.
- Draft RQ2 asked "why" B4 regresses and stated scale dominance as the cause. The B4 regression is significant (9-fold LOMO, p < 0.02), but its mechanism is not isolated (2026-11-01 decision, still standing on this point). The dropout recovery is fold 0 only.
- Draft RQ3 generalized to "multi-sensor benchmarks". The evidence covers SoccerTrack v2 only.

## Facts corrected at the same time (raw-verified)

The pasted draft and `10_writing/latex/sections/01_introduction.tex` / `03_methodology.tex` disagree with raw files on:

| Claim in draft / main_edu sections | Raw-verified value |
|---|---|
| 1 s window, 0.5-1.5 s horizon, multi-label classification | 30 s observation, 5 s horizon, 5 s stride, set prediction (actionness, class, normalized time) |
| 10 classes incl. TACKLE, INTERCEPTION, BLOCK, CLEARANCE, TAKE_ON (main_edu) | PASS, DRIVE, HIGH PASS, OUT, CROSS, THROW IN, BALL PLAYER BLOCK, PLAYER SUCCESSFUL TACKLE, SHOT, HEADER |
| 22 players + ball as state input | players only; ball excluded (D4, label leak) |
| 462 dyads (22 x 21) | up to 35 slots, 595 pairs x 3 = 1,785 dims |
| "mAP@10 = 10-frame cushion" | mAP10 = 10 classes, averaged over tolerances 1-5 s (verified: mean of per-tolerance values equals map_10class) |
| GSR = Global Sports Tracking (main_edu) | Game State Reconstruction |

## Consequences

- 2026-11-08 (researcher approved): `10_writing/latex/sections/01_introduction.tex` replaced with the corrected Overleaf introduction body, and `03_methodology.tex` rewritten with the raw/decision-verified task, inputs, output, loss, metric and synchronization facts (D4, D5, D9, Gate E, relation spec, uncertainty weighting, class weights, z-score fix). Pre-edit copies kept in the session scratchpad only.
- 2026-11-08 (researcher approved), second pass: fixed `main_edu.tex` abstract; `02_related_work.tex` GSR expansion; `04_results_diagnostics.tex` (B0 mAP9 0.0712 → 0.0752 per final_summary.json, Holm/bootstrap wording, B4-vs-B5 Wilcoxon 0.0078 added, scale dominance downgraded to candidate mechanism, dropout rates corrected to 0.0/0.2/0.4 fold 0, dose-response caption corrected from "Gaussian noise σ≈0.35" to corruption fractions); `05_discussion_conclusion.tex` (unsupported 40×40 px, 1 s horizon, gradient-saturation and 2–4 player claims made hypotheses or removed; conclusion rewritten to RQ1–RQ3 evidence); `06_appendix.tex` rewritten. The old appendix had fabricated match IDs (132869–132876), parameter counts (29k–1.32M), hardware (RTX 4090, CUDA 12.2, PyTorch 2.1), hyperparameters (batch 64, cosine schedule, 16 frames at 15 Hz) and a homography reprojection error (1.84 px). It now uses the N3_PREFLIGHT fold table, DATASET_COUNTS_LEDGER per-match windows, B0_B5_ARCHITECTURE parameter counts, and `Reports_Docs_Briefs/N3_Train.ipynb` settings (AdamW lr 1e-4, batch 16, max 60 epochs, patience 5, d_model 128, 4 heads, 4 encoder layers).
- `CLAIM_WORDING_RULES.md` 2026-11-06 additions replaced with supported wording.
- Not changed: figure SVGs (`fig1`–`fig3`) were not inspected for wrong numbers; the defense, poster and publication files repeat the >95%, 462-dyad and scale-dominance claims and were not edited.
- `31_defensibility_and_positioning/CLAIM_WORDING_RULES.md` (2026-11-06 additions) states ">95% of dynamic anticipatory momentum" and "driven by relational scale dominance"; neither is supported by a source found in this vault. Not edited here; flagged.
