# Oral Defense Pocket Card (Printable Index Card)

*Fold in half or save on your phone. Review 10 minutes before entering the examination room.*

---

## SIDE A: The 4 Numbers You Must Memorize

```
+-----------------------------------------------------------------------+
| 1. Remove vs. replace probes (B3):                                    |
|    - Video: remove -15.6%, replace with nearby window's -0.8%         |
|    - State: replace with nearby window's -14.3%                       |
|                                                                       |
| 2. Main Protocol mAP10 Benchmark:                                     |
|    - Floor (B0): 0.0677 | Visual (B1): 0.1270                        |
|    - State (B2): 0.1350 | Fusion (B3): 0.1334                        |
|    - B2 and B3 are level; not statistically separated.               |
|                                                                       |
| 3. Relation encoding (9 held-out matches):                            |
|    - B4 0.1229, B3 0.1347, B5 0.1409                                  |
|    - B4 below B3 (t p = 0.0191) and B5 (p = 0.0119)                   |
|    - Mechanism not isolated                                           |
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
* **What to say:** *"You are mathematically correct: with n=5 folds, the minimum possible Wilcoxon p-value is strictly bounded at 0.0625, making p < 0.05 impossible under that protocol alone. That is why we expanded to an n=9 match-level bootstrap—where 95% CIs for (B2-B1) strictly exclude zero—and in our n=9 leave-one-out diagnostic, B4 is significantly worse than B3 (t-test p = 0.0191)."*

### Trap 2: "Isn't your visual branch weak because you used frozen ResNet-18 instead of a 3D Video Transformer?"
* **What to say:** *"Removing the video costs 15.6% mAP10, but replacing it with a nearby window's video costs only 0.8%; replacing the game state costs 14.3%. Video works as general scene context; the moment-specific information comes from the game state."*

### Trap 3: "Why was there no overall gain from relations?"
* **What to say:** *"No overall gain at this model scale (~1.5M parameters); DRIVE and TACKLE gain under both scorers. PASS falls under the main protocol; B4 rises under the official scorer. Relation-branch dropout at rate 0.4 improves B4 on 8 of 9 held-out matches (0.1229 → 0.1374 mAP10, paired t p = 0.028, exact Wilcoxon p = 0.055) and brings it to the level of B3 and B5, not above."*

---

## 30-Second Opening Hook
> *"This study checks which data problems must be fixed, what a fused anticipation model uses from each input, and whether the way player relations are encoded matters, on SoccerTrack v2. Across 9,928 windows."*
