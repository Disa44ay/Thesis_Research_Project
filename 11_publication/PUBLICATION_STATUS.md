# Publication Status & Strategy Roadmap

**Status:** Locked Framing & Target Venue Portfolio  
**Updated:** 2026-11-06  
**Manuscript Title:** *State Over Pixels? Data Pitfalls, Modality Use and Relation Encoding for Ball Action Anticipation in Football*

---

## 1. Locked Core Contribution
The research has transitioned from a defensive negative result into a high-impact diagnostic contribution:
1. **Modality use:** Removing the video costs 15.6% mAP10, but replacing it with a nearby window's video costs only 0.8%; replacing the game state costs 14.3%. Video works as general scene context; the moment-specific information comes from the game state.
2. **Relation encoding:** The 5-fold ceiling is p = 0.0625; in a separate 9-fold leave-one-match-out experiment with matched normalization, B4 is significantly worse than B3 (t-test p = 0.0191) and than B5 (p = 0.0119); B3 vs B5 is not significant. The mechanism is not isolated.
3. **Relation-Branch Dropout:** Relation-branch dropout at rate 0.4 improves B4 on 8 of 9 held-out matches (0.1229 → 0.1374 mAP10, paired t p = 0.028, exact Wilcoxon p = 0.055) and brings it to the level of B3 and B5, not above.

---

## 2. Target Venue Portfolio

### Tier 1: Premier Computer Vision & Multimedia Workshops
* **CVSports @ CVPR (Computer Vision in Sports Workshop):**
  * *Fit:* Highest domain prestige. Top venue for empirical sports diagnostics, dataset integrity, and multimodal benchmarking.
  * *Format:* 8-page CVPR format.
  * *Key Pitch:* Auditing the assumption of multimodal video backbones in multi-agent anticipation; diagnostic remove and replace probes.
* **MMSports @ ACM Multimedia (Workshop on Multimedia Content Analysis in Sports):**
  * *Fit:* Specialized in multimodal fusion, cross-modal synchronization, and sports video understanding.
  * *Format:* 6-8 pages ACM style.
  * *Key Pitch:* Cross-modal synchronization protocols (GSR/RGB) and representational imbalance between continuous video and discrete coordinates.

### Tier 2: Premier AI / Data Mining in Sports Venues
* **MLSA @ ECML-PKDD (Machine Learning and Data Mining for Sports Analytics):**
  * *Fit:* Highly receptive to rigorous kinematic tracking analysis, trajectory forecasting, and multi-agent inductive bias critiques.
  * *Format:* Springer LNCS format (12-14 pages).
* **MIT Sloan Sports Analytics Conference (Research Paper Track):**
  * *Fit:* Industry and academic impact in practical sports analytics; emphasizes diagnostic results for multi-agent modeling.

### Tier 3: Scopus-Indexed Q1/Q2 Journals
* **IEEE Transactions on Games / IEEE Access:**
  * *Fit:* Full-length archival submission (12-16 pages double-column).
  * *Scope:* Comprehensive methodology, full ablation suites, and extensive action-by-action breakdowns.
* **Applied Intelligence (Springer, Q2/Q1):**
  * *Fit:* Multi-agent reasoning, graph neural network inductive bias diagnostics, and regularized relational learning.

---

## 3. Submission Readiness Checklist
- [x] Full experimental protocol evaluated on 9,928 instances ($B_0$--$B_5$).
- [x] Remove and replace probe results logged.
- [x] Gaussian noise dose-response knee curve documented.
- [x] Statistical validation: $n=9$ bootstrap 95% CIs + paired Wilcoxon tests ($p=0.0191$).
- [x] Relation-branch dropout evaluated: Relation-branch dropout at rate 0.4 improves B4 on 8 of 9 held-out matches (0.1229 → 0.1374 mAP10, paired t p = 0.028, exact Wilcoxon p = 0.055) and brings it to the level of B3 and B5, not above.
- [x] LaTeX thesis draft written in `Thesis_Project/10_writing/latex/`.
- [x] Camera-ready 8-page conference draft written in [`conference_paper.tex`](conference_paper.tex).
- [x] Vector publication figures generated in `Thesis_Project/10_writing/figures/`.
- [x] Defense presentation deck and cheat sheet locked in `Thesis_Project/12_defense/`.
- [x] Peer review simulation and strategic author rebuttal locked in [`PEER_REVIEW_SIMULATION_AND_REBUTTAL.md`](PEER_REVIEW_SIMULATION_AND_REBUTTAL.md).
