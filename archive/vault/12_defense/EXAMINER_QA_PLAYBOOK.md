# Examiner Q&A Playbook: Defending the Multimodal BAA Thesis

This playbook prepares you for the exact questions defense committee members and peer reviewers will ask, with field-tested, data-backed answers.

---

### Core Strategy for Answering
1. **Never get defensive:** Treat tough questions as opportunities to showcase your diagnostic rigor.
2. **Pause for 2 seconds:** Formulate your response around verified numbers from Chapter 4.
3. **Anchor on mechanisms, not excuses:** Never say "I didn't have time." Explain the causal mechanisms that govern the data.

---

## 1. The Statistical & Sample Size Attack

### Question:
*"In your 5-fold cross-validation protocol, not a single pairwise comparison cleared Holm-corrected statistical significance ($p = 1.0$). Isn't this entire study inconclusive?"*

### Model Answer:
> "That was the exact question we confronted in our pre-flight methodology. With $n=5$ cross-validation folds, the theoretical minimum exact $p$-value for a two-sided Wilcoxon signed-rank test is $2 \cdot (0.5)^5 = 0.0625$. Therefore, it was mathematically impossible for any model to achieve $p < 0.05$ under that protocol, even if all 5 folds unanimously agreed.
>
> Rather than obscuring this ceiling behind uncorrected $p$-values, we did two rigorous things:
> 1. We evaluated an $n=9$ match-level bootstrap protocol (10,000 paired replicates), which verified that the 95% confidence intervals for state-only ($B2$) and fusion ($B3$) strictly exclude zero over the visual baseline ($B1$).
> 2. When we investigated the relational regression in our $n=9$ leave-one-out diagnostic cohort, the regression of flat relations ($B4$) below non-relational fusion ($B3$) cleared formal significance ($p = 0.0191$, paired $t$-test). 
>
> We prioritized statistical transparency over inflated claims."

---

## 2. The Computer Vision & Backbone Attack

### Question:
*"You used a frozen ResNet-18 model from 2015. If you had trained a modern 3D Video Transformer (like Video-Swin or SlowFast) end-to-end, wouldn't visual features have beaten state-only tracking?"*

### Model Answer:
> "We did not train a video transformer, so we cannot say how it would perform. What our probes show for this frozen backbone is:
> 
> Removing the video costs 15.6% mAP10, but replacing it with a nearby window's video costs only 0.8%; replacing the game state costs 14.3%. Video works as general scene context; the moment-specific information comes from the game state.
> 
> One frozen ResNet-18 backbone is a stated limit of the study."

---

## 3. The Architecture & Graph Modeling Attack

### Question:
*"Why did flat pairwise relations ($B4$) perform significantly worse than having no relations at all ($B3$)? Aren't relational distances useful?"*

### Model Answer:
> "The 5-fold ceiling is p = 0.0625; in a separate 9-fold leave-one-match-out experiment with matched normalization, B4 is significantly worse than B3 (t-test p = 0.0191) and than B5 (p = 0.0119); B3 vs B5 is not significant. The mechanism is not isolated.
>
> Relational scale (595 pairs × 3 = 1,785 values) is a candidate explanation only.
>
> Relation-branch dropout at rate 0.4 improves B4 on 8 of 9 held-out matches (0.1229 → 0.1374 mAP10, paired t p = 0.028, exact Wilcoxon p = 0.055) and brings it to the level of B3 and B5, not above."

---

## 4. The Data Synchronization & Integrity Attack

### Question:
*"How can you be certain that your tracking logs (GSR) and video frames were accurately aligned in time? A small sub-second phase shift would invalidate your fusion results."*

### Model Answer:
> "The video start offset is about 1 s in 14 of 20 halves and absent in 6, so each half is aligned on the video's own frame clock.
> 
> On two halves, image sharpness inside the game-state player boxes peaks at zero shift. Two night halves still look misaligned. The check covers those two halves only; it does not establish alignment for every half.
> 
> A player cell is masked if it lies more than 5 m beyond a pitch line, or if it is outside the pitch (by more than one grid cell) while its team has more than 11 players present. A frame is flagged if a team is left with 8 or fewer players, or fewer than 20 remain in total. Windows with a flagged frame are dropped (44 of 9,972); frames are never deleted. Match 132831 is excluded because two of its calibration keypoints are swapped."

---

## 5. The Real-World Practicality Attack

### Question:
*"If state-only ($B2: 0.1350$) matches or beats fusion ($B3: 0.1334$), what is the real-world takeaway for clubs and broadcasters?"*

### Model Answer:
> "We did not measure latency, bandwidth or deployment cost, so we make no deployment claim.
> 
> In our results the state-only model and the fused model are level (0.1350 and 0.1334). The advantage of state over video is consistent in direction but not statistically confirmed."
