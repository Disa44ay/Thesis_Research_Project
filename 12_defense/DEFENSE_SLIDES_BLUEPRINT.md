# 12-Slide Thesis Defense Presentation Blueprint

**Title:** State Over Pixels? Data Pitfalls, Modality Use and Relation Encoding for Ball Action Anticipation in Football  
**Duration:** 20 Minutes Presentation + 15 Minutes Q&A  
**Style:** High Academic Rigor, Diagnostic Focus, Evidence-Backed

---

### Slide 1: Title & Framing (0:00 - 1:00)
* **Title:** State Over Pixels? Data Pitfalls, Modality Use and Relation Encoding for Ball Action Anticipation in Football
* **Presenter:** [Your Name] | Advisor: [Advisor Name] | Date: November 2026
* **Core Thesis Statement:** "This study checks which data problems must be fixed, what a fused anticipation model uses from each input, and whether the way player relations are encoded matters, on SoccerTrack v2."

---

### Slide 2: The Multi-Agent Anticipation Challenge (1:00 - 2:30)
* **Action Spotting vs. Anticipation:**
  * *Spotting ($t = t_0$):* Retrospective detection of completed visual cues (ball hitting net, referee whistle).
  * *Anticipation ($\tau \in [0.5\text{s}, 1.5\text{s}]$):* Forecasting intent from subtle pre-action kinematic and visual precursors.
* **The Architectural Assumption:** Modern literature assumes that fusing 4K video + 2D tracking + dense GNNs is strictly optimal.
* **Research questions:** What does a model that combines video and game state actually use from each input: information about the current moment, or only general context? Does adding player-to-player relations help, and does the answer depend on how they are encoded?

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
  * $B4$ (Flat Relational): flat pair features (distance, same team, relative speed), 595 pairs × 3 = 1,785 values ($0.1258$).
  * $B5$ (Attention Relational): attention over player positions and velocities ($0.1285$).

---

### Slide 5: Benchmark Results: The Fusion Paradox (5:30 - 7:30)
* **[Show Main Results Table]:**
  * All informed models operate at $\sim 1.9\times$ the statistical floor.
  * $B2$ (State-only: $0.1350$) beats or matches $B3$ (Fusion: $0.1334$) and $B5$ (Graph: $0.1285$).
  * $B4$ (Flat Relations: $0.1258$) drops below the visual baseline!
* **Statistical Integrity Disclosure:**
  * Pre-registered $n=5$ fold Wilcoxon ceiling: $p_{\min} = 2 \cdot (0.5)^5 = 0.0625$. No model could reach $p < 0.05$.
  * Expanded $n=9$ Match-Level Bootstrap: 95% CIs for $(B2-B1)$ and $(B3-B1)$ stay above zero. The advantage of state over video is consistent in direction but not statistically confirmed.
* **Transition Question:** "Why did flat relations degrade performance, and how much did the network actually rely on the video branch?"

---

### Slide 6: What the Model Uses From Each Input (7:30 - 9:30)
* **[Show Figure 1: Remove vs. Replace Probes]:**
  * **Video:** remove $-15.6\%$, replace with a nearby window's video $-0.8\%$.
  * **State:** remove $-7.5\%$, replace $-14.3\%$.
* **Say:** Removing the video costs 15.6% mAP10, but replacing it with a nearby window's video costs only 0.8%; replacing the game state costs 14.3%. Video works as general scene context; the moment-specific information comes from the game state.

---

### Slide 7: Causal Verification: State-Perturbation Dose Response (9:30 - 11:30)
* **[Show Figure 2: Dose-Response Knee Curve]:**
  * Injected Gaussian noise into state coordinates at fractions $0\%, 25\%, 50\%, 75\%, 100\%$.
  * $B1$ (Visual control) is completely flat.
  * $B2$ and $B3$ exhibit smooth, monotonic, knee-shaped decay.
* **The Defense Point:** Proves the model learned real physical trajectory dependencies rather than exploiting opportunistic data artifacts.

---

### Slide 8: Relation Encoding (11:30 - 13:30)
* **Nine-match leave-one-match-out:** $B5$ $0.1409$, $B3$ $0.1347$, $B4$ $0.1229$.
* **Say:** The 5-fold ceiling is p = 0.0625; in a separate 9-fold leave-one-match-out experiment with matched normalization, B4 is significantly worse than B3 (t-test p = 0.0191) and than B5 (p = 0.0119); B3 vs B5 is not significant. The mechanism is not isolated.
* Relational scale (595 pairs × 3 = 1,785 values) is a candidate explanation only.

---

### Slide 9: Relation-Branch Dropout (13:30 - 15:00)
* **[Show Figure 3: Relation-Branch Dropout]:**
  * Dropout applied to the relation branch of B4. Rate 0.4 was chosen on a single screening fold.
  * Relation-branch dropout at rate 0.4 improves B4 on 8 of 9 held-out matches (0.1229 → 0.1374 mAP10, paired t p = 0.028, exact Wilcoxon p = 0.055) and brings it to the level of B3 and B5, not above.
* **Mechanism:** not isolated.

---

### Slide 10: Class-Level Differences (15:00 - 16:30)
* No overall gain at this model scale (~1.5M parameters); DRIVE and TACKLE gain under both scorers.
* PASS falls under the main protocol; B4 rises under the official scorer.

---

### Slide 11: Limits of the Evidence (16:30 - 18:00)
1. 9 university-level matches of one dataset; accuracy was still rising at 100% of the training matches.
2. One frozen ResNet-18 backbone, and each model was trained once per fold.
3. The removal and replacement probes were run on models trained before input normalization was added.
4. B4 and B5 differ in both input and encoder; the cause of B4's weaker result is not isolated.
5. The dropout rate was chosen on a fold that shares two matches with the nine validation folds.

---

### Slide 12: Conclusion & Defense Takeaways (18:00 - 20:00)
* Removing the video costs 15.6% mAP10, but replacing it with a nearby window's video costs only 0.8%; replacing the game state costs 14.3%. Video works as general scene context; the moment-specific information comes from the game state.
* The 5-fold ceiling is p = 0.0625; in a separate 9-fold leave-one-match-out experiment with matched normalization, B4 is significantly worse than B3 (t-test p = 0.0191) and than B5 (p = 0.0119); B3 vs B5 is not significant. The mechanism is not isolated.
* Relation-branch dropout at rate 0.4 improves B4 on 8 of 9 held-out matches (0.1229 → 0.1374 mAP10, paired t p = 0.028, exact Wilcoxon p = 0.055) and brings it to the level of B3 and B5, not above.
* Thank you to the committee. Open for questions.
