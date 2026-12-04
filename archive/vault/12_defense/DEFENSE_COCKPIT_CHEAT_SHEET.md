# Thesis Defense Cockpit Cheat Sheet
**Topic:** Multimodal Short-Horizon Ball Action Anticipation (SoccerTrack v2)  
**Perspective:** Diagnostic & Causal Empirical Study (Not a Leaderboard SOTA Race)

---

## 1. 30-Second Elevator Pitch
"Our thesis presents an empirical and causal diagnosis of multimodal fusion for short-horizon Ball Action Anticipation on SoccerTrack v2 (9,928 instances). Rather than chasing incremental leaderboard gains, we investigated why complex multimodal and relational architectures frequently fail to beat simple baselines. 

This study checks which data problems must be fixed, what a fused anticipation model uses from each input, and whether the way player relations are encoded matters, on SoccerTrack v2.

1. **Inputs:** Removing the video costs 15.6% mAP10, but replacing it with a nearby window's video costs only 0.8%; replacing the game state costs 14.3%. Video works as general scene context; the moment-specific information comes from the game state.
2. **Relations:** The 5-fold ceiling is p = 0.0625; in a separate 9-fold leave-one-match-out experiment with matched normalization, B4 is significantly worse than B3 (t-test p = 0.0191) and than B5 (p = 0.0119); B3 vs B5 is not significant. The mechanism is not isolated.
3. **Dropout:** Relation-branch dropout at rate 0.4 improves B4 on 8 of 9 held-out matches (0.1229 → 0.1374 mAP10, paired t p = 0.028, exact Wilcoxon p = 0.055) and brings it to the level of B3 and B5, not above."

---

## 2. Master Results Table (ddof=1, 5 Folds, Mean mAP10)

| Variant | Modalities | Mean mAP10 | Mean mAP9 | Wins vs B1 | Core Takeaway |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **B0** | Prior Statistical Floor | $0.0677 \pm 0.0041$ | $0.0752 \pm 0.0045$ | 0 / 5 | Uninformative class distribution baseline |
| **B1** | Visual-Only (ResNet-18) | $0.1270 \pm 0.0102$ | $0.1395 \pm 0.0110$ | Baseline | Frozen visual baseline |
| **B2** | State-Only (positions and velocities) | $\mathbf{0.1350} \pm 0.0129$ | $0.1429 \pm 0.0067$ | 4 / 5 | Highest mAP10 mean, level with B3 |
| **B3** | Multimodal Fusion (Vis + State) | $0.1334 \pm 0.0059$ | $\mathbf{0.1439} \pm 0.0062$ | 4 / 5 | Video and state fused; level with B2 |
| **B4** | Flat Relations (Pairwise vectors) | $0.1258 \pm 0.0107$ | $0.1364 \pm 0.0110$ | 2 / 5 | Below B3 in the 5-fold means, not significant |
| **B5** | Attention Relations (positions and velocities) | $0.1285 \pm 0.0060$ | $0.1402 \pm 0.0065$ | 2 / 5 | No gain over B3 |

---

## 3. The Decisive Empirical Proofs

### A. Removal and replacement probes (% change from baseline, B3)
* **Remove video:** $-15.6\%$
* **Replace video with a nearby window's:** $-0.8\%$
* **Remove state:** $-7.5\%$
* **Replace state:** $-14.3\%$
* *Say:* Removing the video costs 15.6% mAP10, but replacing it with a nearby window's video costs only 0.8%; replacing the game state costs 14.3%. Video works as general scene context; the moment-specific information comes from the game state.

### B. Relational Diagnostics & Dropout Regularization ($n=9$ Leave-One-Match-Out)
* **$B3$ (No Relations):** $0.1347 \pm 0.0090$
* **$B4$ (Flat Relations):** $0.1229 \pm 0.0156$ $\rightarrow$ **$p = 0.0191$ vs $B3$**
* **$B5$ (Attention Relations):** $0.1409 \pm 0.0128$ $\rightarrow$ **$p = 0.0119$ vs $B4$**
* **$B4$ + Branch Dropout ($p=0.4$):** Relation-branch dropout at rate 0.4 improves B4 on 8 of 9 held-out matches (0.1229 → 0.1374 mAP10, paired t p = 0.028, exact Wilcoxon p = 0.055) and brings it to the level of B3 and B5, not above.
* *Mechanism:* not isolated.

---

## 4. Statistical Defense Script (Pre-Registered Ceilings)
* **Why no $p < 0.05$ on 5 folds?**  
  Minimum possible two-sided exact Wilcoxon signed-rank $p$-value at $n=5$ is $2 \cdot (0.5)^5 = 0.0625$. A $p < 0.05$ was mathematically impossible. This was pre-registered in pre-flight, not an after-the-fact excuse.
* **Match-Level Bootstrap ($n=9$):**  
  10,000 paired bootstrap iterations show that $(B2 - B1)$ and $(B3 - B1)$ strictly exclude zero, The advantage of state over video is consistent in direction but not statistically confirmed.
* **Diagnostic Significance:**  
  The regression of $B4$ below $B3$ cleared formal significance ($p = 0.0191$).

---

## 5. Dataset & Pipeline Provenance
* **Dataset:** SoccerTrack v2 (Pinned commit `325bd4c5`, Lock SHA `12384556...0767ab`).
* **Instances:** 9 matches, 18 halves, 9,928 clean windows.
* **Off-pitch rule:** A player cell is masked if it lies more than 5 m beyond a pitch line, or if it is outside the pitch (by more than one grid cell) while its team has more than 11 players present. A frame is flagged if a team is left with 8 or fewer players, or fewer than 20 remain in total. Windows with a flagged frame are dropped (44 of 9,972); frames are never deleted.
* **Alignment:** The video start offset is about 1 s in 14 of 20 halves and absent in 6, so each half is aligned on the video's own frame clock. On two halves, image sharpness inside the game-state player boxes peaks at zero shift. Two night halves still look misaligned. Match 132831 is excluded because two of its calibration keypoints are swapped.
