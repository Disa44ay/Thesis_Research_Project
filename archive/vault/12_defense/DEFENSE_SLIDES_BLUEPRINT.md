# 12-Slide Thesis Defense Presentation Blueprint

**Title:** Positions Over Pixels? What a Fused Model Uses to Anticipate Football Actions  
**Duration:** 20 Minutes Presentation + 15 Minutes Q&A  
**Style:** High Academic Rigor, Diagnostic Focus, Evidence-Backed

---

### Slide 1: Title & Framing (0:00 - 1:00)
* **Title:** Positions Over Pixels? What a Fused Model Uses to Anticipate Football Actions
* **Presenter:** [Your Name] | Advisor: [Advisor Name] | Date: November 2026
* **Core Thesis Statement:** "This study checks which data problems must be fixed, what a fused anticipation model uses from each input, and whether the way player relations are encoded matters, on SoccerTrack v2."

---

### Slide 2: The Multi-Agent Anticipation Challenge (1:00 - 2:30)
* **Action Spotting vs. Anticipation:**
  * *Spotting ($t = t_0$):* Retrospective detection of completed visual cues (ball hitting net, referee whistle).
  * *Anticipation:* From the last 30 seconds of a match, the model predicts every ball action in the next 5 seconds.
* **The Architectural Assumption:** Modern literature assumes that fusing 4K video + 2D tracking + dense GNNs is strictly optimal.
* **Research questions:** What does a model that combines video and game state actually use from each input: information about the current moment, or only general context? Does adding player-to-player relations help, and does the answer depend on how they are encoded?

---

### Slide 3: Dataset Integrity & Pre-Flight Protocols (2:30 - 4:00)
* **Benchmark:** SoccerTrack v2 (9 matches, 18 halves, 9,928 window instances).
* **Pinned Checksum:** Commit `325bd4c5`, Lock SHA `12384556...0767ab`.
* **Data audit:**
  * Timing: The video start offset is about 1 s in 14 of 20 halves and absent in 6, so each half is aligned on the video's own frame clock. On two halves, image sharpness inside the game-state player boxes peaks at zero shift. Two night halves still look misaligned.
  * Cleaning: A player cell is masked if it lies more than 5 m beyond a pitch line, or if it is outside the pitch (by more than one grid cell) while its team has more than 11 players present. A frame is flagged if a team is left with 8 or fewer players, or fewer than 20 remain in total. Windows with a flagged frame are dropped (44 of 9,972); frames are never deleted.
  * Exclusion: Match 132831 is excluded because two of its calibration keypoints are swapped.

---

### Slide 4: The Controlled Spectrum: Baselines B0 to B5 (4:00 - 5:30)
* **Unified Modular Codebase (Identical Hyperparameters):**
  * $B0$ (Prior Floor): Uninformative statistical class distribution ($0.0677$).
  * $B1$ (Visual Only): Frozen ResNet-18 features, then one linear layer per time step ($0.1270$).
  * $B2$ (State Only): player positions + velocities ($0.1350$).
  * $B3$ (Multimodal Fusion): Intermediate concatenation bottleneck ($0.1334$).
  * $B4$ (Flat Relational): flat pair features (distance, same team, relative speed), 595 pairs × 3 = 1,785 values ($0.1258$).
  * $B5$ (Attention Relational): attention over player positions and velocities ($0.1285$).

---

### Slide 5: Benchmark Results: The Fusion Paradox (5:30 - 7:30)
* **[Show Main Results Table]:**
  * All informed models operate at $\sim 1.9\times$ the statistical floor.
  * $B2$ (State-only: $0.1350$) beats or matches $B3$ (Fusion: $0.1334$) and $B5$ (Attention: $0.1285$).
  * $B4$ (Flat Relations: $0.1258$) scores just below the visual baseline.
* **Statistical Integrity Disclosure:**
  * Pre-registered $n=5$ fold Wilcoxon ceiling: $p_{\min} = 2 \cdot (0.5)^5 = 0.0625$. No model could reach $p < 0.05$.
  * Expanded $n=9$ Match-Level Bootstrap: 95% CIs for $(B2-B1)$ and $(B3-B1)$ stay above zero. The advantage of state over video is consistent in direction but not statistically confirmed.
* **Transition Question:** "Why did flat relations not help, and how much did the network actually rely on the video branch?"

---

### Slide 6: What the Model Uses From Each Input (7:30 - 9:30)
* **[Show Figure 1: Remove vs. Replace Probes]:**
  * **Video:** remove $-15.6\%$, replace with a nearby window's video $-0.8\%$.
  * **State:** remove $-7.5\%$, replace $-14.3\%$.
* **Say:** Removing the video costs 15.6% mAP10, but replacing it with a nearby window's video costs only 0.8%; replacing the game state costs 14.3%. Video works as general scene context; the moment-specific information comes from the game state.

---

### Slide 7: Removing Players Step by Step (9:30 - 11:30)
* **[Show Figure 2: player removal]:**
  * Players removed at test time: $0\%, 25\%, 50\%, 75\%, 100\%$.
  * B2 and B3 stay roughly level up to half of the players and then fall. B1, which never reads the game state, stays flat, which confirms that the test changes only the game state.
* **The Defense Point:** The models use the content of the game state, not only whether it is present.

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
