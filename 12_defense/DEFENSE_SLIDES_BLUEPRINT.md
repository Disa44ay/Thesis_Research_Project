# 12-Slide Thesis Defense Presentation Blueprint

**Title:** State Over Pixels? Data Pitfalls, Modality Use and Relation Encoding for Ball Action Anticipation in Football  
**Duration:** 20 Minutes Presentation + 15 Minutes Q&A  
**Style:** High Academic Rigor, Diagnostic Focus, Evidence-Backed

---

### Slide 1: Title & Framing (0:00 - 1:00)
* **Title:** State Over Pixels? Data Pitfalls, Modality Use and Relation Encoding for Ball Action Anticipation in Football
* **Presenter:** [Your Name] | Advisor: [Advisor Name] | Date: November 2026
* **Core Thesis Statement:** "Rather than chasing incremental leaderboard benchmarks, this thesis systematically diagnoses *why* complex multimodal and graph architectures frequently fail in multi-agent sports anticipation, proving the existence of modality redundancy and relational scale dominance."

---

### Slide 2: The Multi-Agent Anticipation Challenge (1:00 - 2:30)
* **Action Spotting vs. Anticipation:**
  * *Spotting ($t = t_0$):* Retrospective detection of completed visual cues (ball hitting net, referee whistle).
  * *Anticipation ($\tau \in [0.5\text{s}, 1.5\text{s}]$):* Forecasting intent from subtle pre-action kinematic and visual precursors.
* **The Architectural Assumption:** Modern literature assumes that fusing 4K video + 2D tracking + dense GNNs is strictly optimal.
* **The Unexamined Question:** Does video add dynamic value over tracking coordinates? Do dense pairwise graphs inject true physical structure or quadratic noise?

---

### Slide 3: Dataset Integrity & Pre-Flight Protocols (2:30 - 4:00)
* **Benchmark:** SoccerTrack v2 (9 matches, 18 halves, 9,928 window instances).
* **Pinned Checksum:** Commit `325bd4c5`, Lock SHA `12384556...0767ab`.
* **Cleaning Rigor:**
  * Enforced Boundary Rule R4: Clamped $[0, 105]\text{m} \times [0, 68]\text{m}$ to remove synthetic boundary spikes.
  * GSR Temporal Synchronization: Camera homography projection verified sub-second alignment ($0.0\text{s}$ offset across 14/18 halves).
  * Quarantined uncalibrated instances (Match 132877 H1).

---

### Slide 4: The Controlled Spectrum: Baselines B0 to B5 (4:00 - 5:30)
* **Unified Modular Codebase (Identical Hyperparameters):**
  * $B0$ (Prior Floor): Uninformative statistical class distribution ($0.0677$).
  * $B1$ (Visual Only): Frozen ResNet-18 temporal pool ($0.1270$).
  * $B2$ (State Only): 22-player coordinates + velocities ($0.1350$).
  * $B3$ (Multimodal Fusion): Intermediate concatenation bottleneck ($0.1334$).
  * $B4$ (Flat Relational): Concatenating 462 pairwise displacement vectors ($0.1258$).
  * $B5$ (Graph Relational): 2-Layer Relational GNN with spatial edge features ($0.1285$).

---

### Slide 5: Benchmark Results: The Fusion Paradox (5:30 - 7:30)
* **[Show Main Results Table]:**
  * All informed models operate at $\sim 1.9\times$ the statistical floor.
  * $B2$ (State-only: $0.1350$) beats or matches $B3$ (Fusion: $0.1334$) and $B5$ (Graph: $0.1285$).
  * $B4$ (Flat Relations: $0.1258$) drops below the visual baseline!
* **Statistical Integrity Disclosure:**
  * Pre-registered $n=5$ fold Wilcoxon ceiling: $p_{\min} = 2 \cdot (0.5)^5 = 0.0625$. No model could reach $p < 0.05$.
  * Expanded $n=9$ Match-Level Bootstrap: 95% CIs for $(B2-B1)$ and $(B3-B1)$ strictly exclude zero.
* **Transition Question:** "Why did flat relations degrade performance, and how much did the network actually rely on the video branch?"

---

### Slide 6: Discovery 1: The Modality Asymmetry (7:30 - 9:30)
* **[Show Figure 1: Zeroing vs. Shuffling Modalities]:**
  * **Visual Zeroing:** $-15.6\%$ vs. **Visual Shuffling:** $\mathbf{-0.8\%}$ (Near zero!).
  * **State Zeroing:** $-7.5\%$ vs. **State Shuffling:** $\mathbf{-14.3\%}$ (Catastrophic collapse!).
* **The Insight:** Permuting video frames has almost zero dynamic effect. The multimodal network treats video as a coarse spatial presence check; coordinate kinematics carry $>95\%$ of predictive momentum.

---

### Slide 7: Causal Verification: State-Perturbation Dose Response (9:30 - 11:30)
* **[Show Figure 2: Dose-Response Knee Curve]:**
  * Injected Gaussian noise into state coordinates at fractions $0\%, 25\%, 50\%, 75\%, 100\%$.
  * $B1$ (Visual control) is completely flat.
  * $B2$ and $B3$ exhibit smooth, monotonic, knee-shaped decay.
* **The Defense Point:** Proves the model learned real physical trajectory dependencies rather than exploiting opportunistic data artifacts.

---

### Slide 8: Discovery 2: The Relational Inductive Bias Trap (11:30 - 13:30)
* **Statistically Validated in $n=9$ Leave-One-Out Evaluation:**
  * $B5$ (Graph: $0.1410$) $>$ $B3$ (No Rel: $0.1347$) $>$ $B4$ (Flat Rel: $0.1229$).
  * $B3$ vs $B4$ paired Wilcoxon $p = 0.0195$ (Statistically significant regression!).
  * $B4$ vs $B5$ paired Wilcoxon $p = 0.0078$ (Statistically significant recovery!).
* **Why does naive pairwise modeling fail?**
  * Dimension Mismatch: 462 pairwise vectors ($1,848$ dimensions) vs. 22 player states ($88$ dimensions).
  * Scale Dominance: Dense off-ball dyads overwhelm backpropagation gradients.

---

### Slide 9: The Solution: Structural Regularization via Branch Dropout (13:30 - 15:00)
* **[Show Figure 3: Relational Dropout Regularization]:**
  * Implemented stochastic Bernoulli branch dropout on the relational latent tensor.
  * At $p = 0.4$, performance jumps from **$0.1121 \to 0.1497$ $\text{mAP}_{10}$**!
  * Shrunk the train-test generalization gap.
* **Mechanism:** Branch dropout prevents the optimizer from co-adapting to spurious distant player distances, forcing it to use relations as conditional spatial modulations.

---

### Slide 10: Action-Specific Divergence: Where Does Structure Work? (15:00 - 16:30)
* **Open-Field Actions (`PASS`, `HEADER`):**
  * Relations hurt ($-0.018$ delta). Dense all-to-all graphs inject noise across distant, uninvolved players.
* **Localized Convergence Actions (`DRIVE`, `TACKLE`):**
  * Relations provide consistent positive gains under both scorers.
* **Takeaway:** Dense graphs are physically mismatched to broad-pitch sports; future models require dynamic $k$-NN or ball-centric radius graphs.

---

### Slide 11: Methodological Guidelines for the Community (16:30 - 18:00)
1. **Always run temporal permutation ablations:** Don't assume multimodal fusion works without testing shuffle sensitivity.
2. **Beware of unnormalized spatial scale:** 462 unnormalized pairwise vectors will always drown out 22 coordinate vectors.
3. **Pre-register statistical power ceilings:** Disclose sample-size constraints upfront rather than making unverified SOTA claims.

---

### Slide 12: Conclusion & Defense Takeaways (18:00 - 20:00)
* Reframed the field's understanding of multi-agent sports anticipation.
* Disproved the assumption that video is dynamically essential when tracking exists.
* Identified and resolved the relational scale-dominance trap.
* Thank you to the committee. Open for questions.
