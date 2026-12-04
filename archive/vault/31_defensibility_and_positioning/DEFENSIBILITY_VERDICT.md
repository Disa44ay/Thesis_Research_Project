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
*"State Over Pixels? Data Pitfalls, Modality Use and Relation Encoding for Ball Action Anticipation in Football."* The current title, set 2026-11-11, is *"Positions Over Pixels? What a Fused Model Uses to Anticipate Football Actions."*

Under this reframing, the project reports two findings and one follow-up experiment:

1. **Modality use:**
   - Removing the video costs 15.6% mAP10, but replacing it with a nearby window's video costs only 0.8%; replacing the game state costs 14.3%. Video works as general scene context; the moment-specific information comes from the game state.
2. **Relation encoding:**
   - The 5-fold ceiling is p = 0.0625; in a separate 9-fold leave-one-match-out experiment with matched normalization, B4 is significantly worse than B3 (t-test p = 0.0191) and than B5 (p = 0.0119); B3 vs B5 is not significant. The mechanism is not isolated.
3. **Relation-Branch Dropout:**
   - Relation-branch dropout at rate 0.4 improves B4 on 8 of 9 held-out matches (0.1229 → 0.1374 mAP10, paired t p = 0.028, exact Wilcoxon p = 0.055) and brings it to the level of B3 and B5, not above.

---

## 2. Defensibility Checklist

| Requirement | Defense Status | Publication Status |
| :--- | :--- | :--- |
| **Integrity & Clean Data** | Pinned SHA `325bd4c5`, off-pitch rule, per-half start offset, two-half alignment check | Validated across 9 matches (9,928 instances) |
| **Baseline Spectrum ($B_0$–$B_5$)** | Controlled (identical hyperparameters, receptive fields, loss weights) | Standardized architecture ablation |
| **Statistical Rigor** | Pre-registered $n=5$ Wilcoxon ceiling ($p=0.0625$); $n=9$ Bootstrap 95% CIs | Statistically significant regression ($B_4 < B_3, p=0.0191$) |
| **Causal Controls** | Remove vs. replace probes + player-removal test | Figure 1 and Figure 2 vector evidence |
| **Relation-Branch Dropout** | Improves $B_4$ on 8 of 9 held-out matches ($0.1229 \to 0.1374$, paired $t$ $p=0.028$, exact Wilcoxon $p=0.055$), to the level of $B_3$ and $B_5$, not above | Figure 3 vector evidence |
| **Formatting Compliance** | Matches East Delta University (EDU) official CSE template | Overleaf package generated (`EDU_Thesis_Overleaf_Package.zip`) |

---

## 3. Publication Readiness
The project is packaged for two primary venue formats:
* **Workshop / Conference Track:** 8-page CVPR/IEEE draft targeting **CVSports @ CVPR** or **MMSports @ ACM Multimedia** (`Thesis_Project/11_publication/conference_paper.tex`).
* **Archival Journal Track:** Full-length submission targeting **IEEE Transactions on Games** or **Applied Intelligence (Springer, Q2/Q1)**.
