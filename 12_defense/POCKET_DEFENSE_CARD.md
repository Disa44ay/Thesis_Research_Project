# Oral Defense Pocket Card (Printable Index Card)

*Fold in half or save on your phone. Review 10 minutes before entering the examination room.*

---

## SIDE A: The 4 Numbers You Must Memorize

```
+-----------------------------------------------------------------------+
| 1. Modality Shuffling Impact (Causal Proof):                         |
|    - Visual Shuffling: -0.8%  (Frame order is completely ignored)     |
|    - State Shuffling:  -14.3% (Coordinate dynamics drive prediction)  |
|                                                                       |
| 2. Main Protocol mAP10 Benchmark:                                     |
|    - Floor (B0): 0.0677 | Visual (B1): 0.1270                        |
|    - State (B2): 0.1350 | Fusion (B3): 0.1334                        |
|    - State-only B2 matches or beats multimodal fusion B3.             |
|                                                                       |
| 3. Relational Regression (Scale-Dominance Trap):                      |
|    - Flat Relations (B4): 0.1229 vs. No-Relations (B3): 0.1347        |
|    - Statistically significant drop: p = 0.0191 (t-test / Wilcoxon)   |
|    - Cause: 462 dyads (1,848 dims) swamp 22 player coords (88 dims)  |
|                                                                       |
| 4. Relation-Branch Dropout (rate 0.4):                                |
|    - Improves B4 on 8 of 9 held-out matches.                          |
|    - 0.1229 -> 0.1374 mAP10, paired t p = 0.028, Wilcoxon p = 0.055   |
|    - Brings B4 to the level of B3 and B5, not above.                  |
+-----------------------------------------------------------------------+
```

---

## SIDE B: The 3 Traps to Defuse

### Trap 1: "None of your 5-fold CV comparisons are statistically significant (Holm p = 1.0)!"
* **What to say:** *"You are mathematically correct: with n=5 folds, the minimum possible Wilcoxon p-value is strictly bounded at 0.0625, making p < 0.05 impossible under that protocol alone. That is why we expanded to an n=9 match-level bootstrap—where 95% CIs for (B2-B1) strictly exclude zero—and in our n=9 leave-one-out diagnostic, the B4 relational regression is statistically confirmed at p = 0.0191."*

### Trap 2: "Isn't your visual branch weak because you used frozen ResNet-18 instead of a 3D Video Transformer?"
* **What to say:** *"Our causal probe proves the network did use the visual features: zeroing video causes a -15.6% drop. But when we permute frame sequence, performance drops by only -0.8%. Broadcast cameras are 50m away; visual features provide coarse spatial context, while coordinate kinematics carry over 95% of anticipatory momentum."*

### Trap 3: "Why did relations hurt overall if they are supposed to help?"
* **What to say:** *"Relational scale dominance. In open-field actions like PASS, connecting all 22 players injects noise across 20 irrelevant players (-0.018 drop). But in localized convergence actions like DRIVE and TACKLE, relations consistently improve accuracy. Relation-branch dropout at rate 0.4 improves B4 on 8 of 9 held-out matches (0.1229 → 0.1374 mAP10, paired t p = 0.028, exact Wilcoxon p = 0.055) and brings it to the level of B3 and B5, not above."*

---

## 30-Second Opening Hook
> *"Esteemed committee, while the literature presumes that combining 4K video and dense relational GNNs is strictly optimal, our research systematically diagnoses why this assumption fails. Across 9,928 instances, we demonstrate that video sequences are temporally redundant (-0.8% shuffle impact) and dense graphs suffer from relational scale dominance (p = 0.0191), establishing that tracking kinematics drive over 95% of anticipatory momentum."*
