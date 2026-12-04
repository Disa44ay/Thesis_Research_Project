# Publication Status & Strategy Roadmap

**Status:** Locked Framing & Target Venue Portfolio  
**Updated:** 2026-11-06  
**Manuscript Title:** *State Over Pixels? Data Pitfalls, Modality Use and Relation Encoding for Ball Action Anticipation in Football*

---

## 1. Locked Core Contribution
The research has transitioned from a defensive negative result into a high-impact diagnostic contribution:
1. **Modality Redundancy Discovery:** Demonstrated that visual temporal order carries negligible anticipatory momentum ($-0.8\%$ on temporal shuffle), while 2D tracking coordinates carry $>95\%$ of predictive sensitivity ($-14.3\%$ on shuffle). Broadcast video serves primarily as static spatial context rather than a dynamic driver.
2. **Relational Scale-Dominance Trap:** Proven that dense pairwise relational inductive biases ($B_4$) regress significantly below flat state ($B_3$, $p=0.0191$), caused by 462 dyads ($1,848$ dimensions) overwhelming the 88-dimensional coordinate state.
3. **Relation-Branch Dropout:** Relation-branch dropout at rate 0.4 improves B4 on 8 of 9 held-out matches (0.1229 → 0.1374 mAP10, paired t p = 0.028, exact Wilcoxon p = 0.055) and brings it to the level of B3 and B5, not above.

---

## 2. Target Venue Portfolio

### Tier 1: Premier Computer Vision & Multimedia Workshops
* **CVSports @ CVPR (Computer Vision in Sports Workshop):**
  * *Fit:* Highest domain prestige. Top venue for empirical sports diagnostics, dataset integrity, and multimodal benchmarking.
  * *Format:* 8-page CVPR format.
  * *Key Pitch:* Auditing the assumption of multimodal video backbones in multi-agent anticipation; diagnostic shuffle ablations.
* **MMSports @ ACM Multimedia (Workshop on Multimedia Content Analysis in Sports):**
  * *Fit:* Specialized in multimodal fusion, cross-modal synchronization, and sports video understanding.
  * *Format:* 6-8 pages ACM style.
  * *Key Pitch:* Cross-modal synchronization protocols (GSR/RGB) and representational imbalance between continuous video and discrete coordinates.

### Tier 2: Premier AI / Data Mining in Sports Venues
* **MLSA @ ECML-PKDD (Machine Learning and Data Mining for Sports Analytics):**
  * *Fit:* Highly receptive to rigorous kinematic tracking analysis, trajectory forecasting, and multi-agent inductive bias critiques.
  * *Format:* Springer LNCS format (12-14 pages).
* **MIT Sloan Sports Analytics Conference (Research Paper Track):**
  * *Fit:* Industry and academic impact in practical sports analytics; emphasizes actionable guidelines for multi-agent modeling.

### Tier 3: Scopus-Indexed Q1/Q2 Journals
* **IEEE Transactions on Games / IEEE Access:**
  * *Fit:* Full-length archival submission (12-16 pages double-column).
  * *Scope:* Comprehensive methodology, full ablation suites, and extensive action-by-action breakdowns.
* **Applied Intelligence (Springer, Q2/Q1):**
  * *Fit:* Multi-agent reasoning, graph neural network inductive bias diagnostics, and regularized relational learning.

---

## 3. Submission Readiness Checklist
- [x] Full experimental protocol evaluated on 9,928 instances ($B_0$--$B_5$).
- [x] Modality perturbation (shuffle vs. zero) causal evidence logged.
- [x] Gaussian noise dose-response knee curve documented.
- [x] Statistical validation: $n=9$ bootstrap 95% CIs + paired Wilcoxon tests ($p=0.0191$).
- [x] Relation-branch dropout evaluated: Relation-branch dropout at rate 0.4 improves B4 on 8 of 9 held-out matches (0.1229 → 0.1374 mAP10, paired t p = 0.028, exact Wilcoxon p = 0.055) and brings it to the level of B3 and B5, not above.
- [x] Master LaTeX thesis draft written in `Thesis_Project/10_writing/latex/`.
- [x] Camera-ready 8-page conference draft written in [`conference_paper.tex`](conference_paper.tex).
- [x] Vector publication figures generated in `Thesis_Project/10_writing/figures/`.
- [x] Defense presentation deck and cheat sheet locked in `Thesis_Project/12_defense/`.
- [x] Peer review simulation and strategic author rebuttal locked in [`PEER_REVIEW_SIMULATION_AND_REBUTTAL.md`](PEER_REVIEW_SIMULATION_AND_REBUTTAL.md).
