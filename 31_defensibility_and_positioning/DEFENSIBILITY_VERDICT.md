---
type: assessment
status: current
release: "Release 08 (Post-Diagnostic Reframing)"
date: "2026-11-06"
evidence: PRIMARY_DIAGNOSTIC
sources:
  - "Thesis_Project/10_writing/latex/main_edu.tex"
  - "Thesis_Project/11_publication/conference_paper.tex"
  - "Thesis_Project/29_results_and_evidence/"
related:
  - "[[31_defensibility_and_positioning/LIMITATIONS_REGISTER]]"
  - "[[29_results_and_evidence/RQ1_ANSWER]]"
  - "[[29_results_and_evidence/RQ2_ANSWER]]"
---

# Defensibility & Publication Verdict (Updated 2026-11-06)

**Verdict:** **Defensible for both the Thesis Defense bar AND standalone Academic Publication**.

---

## 1. What Changed: From "Defensive Negative Result" to "Empirical Diagnostic Contribution"
In previous releases (October 2026), the work was framed as an engineering horse-race attempting to prove that multimodal fusion and GNNs beat unimodal state tracking. Because $B_3$ and $B_5$ did not beat $B_2$, and the 5-fold CV protocol hit a mathematical Wilcoxon floor ($p_{\min} = 0.0625$), the work was deemed "not yet a strong standalone publication claim."

On **2026-11-06**, the work was formally reframed around a diagnostic and causal contribution:
*"State Over Pixels? Data Pitfalls, Modality Use and Relation Encoding for Ball Action Anticipation in Football."*

Under this reframing, the project possesses two major empirical discoveries and one algorithmic fix:

1. **Modality Dominance Asymmetry (Causal Shuffling Discovery):**
   - Video temporal shuffling induces near-zero degradation ($-0.8\%$), whereas player coordinate shuffling induces immediate collapse ($-14.3\%$).
   - Video serves as a static spatial anchor; coordinate kinematics drive $>95\%$ of predictive momentum.
2. **The Relational Scale-Dominance Trap (Statistically Confirmed):**
   - Under $n=9$ leave-one-out testing, dense pairwise relations ($B_4$) regress significantly below non-relational state ($B_3$): paired $t$-test $p = 0.0191$, Wilcoxon $p = 0.0195$.
   - Diagnosed root cause: 462 pairwise dyads ($1,848$ dimensions) swamp the 88 coordinate dimensions.
3. **Relation-Branch Dropout:**
   - Relation-branch dropout at rate 0.4 improves B4 on 8 of 9 held-out matches (0.1229 → 0.1374 mAP10, paired t p = 0.028, exact Wilcoxon p = 0.055) and brings it to the level of B3 and B5, not above.

---

## 2. Defensibility Checklist

| Requirement | Defense Status | Publication Status |
| :--- | :--- | :--- |
| **Integrity & Clean Data** | Locked (Pinned SHA `325bd4c5`, Rule R4 bounds, GSR sync verified) | Validated across 9 matches (9,928 instances) |
| **Baseline Spectrum ($B_0$–$B_5$)** | Controlled (identical hyperparameters, receptive fields, loss weights) | Standardized architecture ablation |
| **Statistical Rigor** | Pre-registered $n=5$ Wilcoxon ceiling ($p=0.0625$); $n=9$ Bootstrap 95% CIs | Statistically significant regression ($B_4 < B_3, p=0.0191$) |
| **Causal Controls** | Zeroing vs. Shuffling ablations + Gaussian coordinate dose-response knee curve | Figure 1 and Figure 2 vector evidence |
| **Relation-Branch Dropout** | Improves $B_4$ on 8 of 9 held-out matches ($0.1229 \to 0.1374$, paired $t$ $p=0.028$, exact Wilcoxon $p=0.055$), to the level of $B_3$ and $B_5$, not above | Figure 3 vector evidence |
| **Formatting Compliance** | Matches East Delta University (EDU) official CSE template | Overleaf package generated (`EDU_Thesis_Overleaf_Package.zip`) |

---

## 3. Publication Readiness
The project is packaged for two primary venue formats:
* **Workshop / Conference Track:** 8-page CVPR/IEEE draft targeting **CVSports @ CVPR** or **MMSports @ ACM Multimedia** (`Thesis_Project/11_publication/conference_paper.tex`).
* **Archival Journal Track:** Full-length submission targeting **IEEE Transactions on Games** or **Applied Intelligence (Springer, Q2/Q1)**.
