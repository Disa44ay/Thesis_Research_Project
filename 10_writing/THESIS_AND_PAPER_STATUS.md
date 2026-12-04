# Thesis and Paper Status

**Status:** Active Manuscript & Defense Package Locked  
**Updated:** 2026-11-06  
**Framing:** Causal & Diagnostic Empirical Study of Multimodal Sports Anticipation

---

## 1. Project Framing Update
The scientific framing has officially pivoted from an apologetic "horse-race benchmark" (where $B4/B5$ failed to beat $B2$, and $n=5$ folds lacked statistical power) to a **rigorous empirical & diagnostic contribution**:
* **Final Paper & Thesis Title:** State Over Pixels? Data Pitfalls, Modality Use and Relation Encoding for Ball Action Anticipation in Football
* **Target Venues:** CVsports (CVPR Workshop), MMSports (ACM Multimedia), IEEE/Springer Sports Analytics journals.

---

## 2. Core Deliverables Generated in the Repository

### A. Defense Package (`Thesis_Project/12_defense/`)
* [`DEFENSE_COCKPIT_CHEAT_SHEET.md`](../12_defense/DEFENSE_COCKPIT_CHEAT_SHEET.md): 1-page high-density reference sheet with master benchmark numbers, p-values, and core proofs.
* [`DEFENSE_SLIDES_BLUEPRINT.md`](../12_defense/DEFENSE_SLIDES_BLUEPRINT.md): 12-slide presentation structure with slide-by-slide 20-minute pacing guide.
* [`EXAMINER_QA_PLAYBOOK.md`](../12_defense/EXAMINER_QA_PLAYBOOK.md): Committee trap questions and data-anchored model answers for CV, Sports Analytics, and Stats examiners.
* [`DEFENSE_STATUS.md`](../12_defense/DEFENSE_STATUS.md): Defense preparation status log.

### B. Figure & Script Generation (`Thesis_Project/10_writing/`)
* [`scripts/generate_thesis_figures.py`](scripts/generate_thesis_figures.py): Standalone Python script that generates publication-quality vector PDF plots:
  * `fig1_modality_perturbation.pdf`: Zeroing vs. Shuffling Modality Asymmetry.
  * `fig2_dose_response.pdf`: State Perturbation Knee-Curve.
  * `fig3_relational_regularization.pdf`: Relational Regression ($p=0.019$) and Dropout Recovery ($p=0.4$).

---

## 3. Manuscript Outline & Drafting Map
* **Chapter 1 (Introduction):** Motivation, multi-agent anticipation challenge, formal problem formulation, and research questions.
* **Chapter 2 (Related Work):** Action spotting vs. anticipation, multimodal sports fusion, and relational inductive biases.
* **Chapter 3 (Methodology):** Data pipeline (N1–N4), Rule R4 cleaning, GSR zero-offset alignment verification, and mathematical formulation of baselines $B0$–$B5$.
* **Chapter 4 (Results & Diagnostics):** Benchmark performance, causal zeroing vs. shuffling ablations, dose-response curves, and resolving the relational regression ($B4 < B3$) via branch dropout ($p=0.4$).
* **Chapter 5 (Discussion & Conclusion):** Why vision is redundant at short horizons, why dense graphs fail, concrete design guidelines for the community, and honest limitations.
* **Chapter 6 (Appendix):** Model parameter counts, training hyperparameters, match census, and homography formulation.

---

## 4. Submission & Reader Deliverables
* [`latex/main_edu.tex`](latex/main_edu.tex): Master thesis monograph formatted for East Delta University (US Letter, 1.5" left margin, double-spaced TNR, EDU crests, Board of Examiners signature blocks, AI disclosure, and IEEE bibliography).
* [`thesis_reader.html`](thesis_reader.html): Standalone browser-based monograph reader with chapter navigation, math, embedded figures, and tables (no LaTeX compiler needed to read).
* [`ADVISOR_SUBMISSION_MEMO.md`](ADVISOR_SUBMISSION_MEMO.md): Official supervisor submission memo and executive summary.
* [`EDU_Thesis_Overleaf_Package.zip`](EDU_Thesis_Overleaf_Package.zip): Ready-to-upload ZIP for Overleaf containing the entire thesis manuscript and assets.
