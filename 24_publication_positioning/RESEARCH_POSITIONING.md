---
type: publication-positioning
status: locked
related:
  - "[[../10_writing/latex/main.tex]]"
  - "[[../11_publication/PUBLICATION_STATUS.md]]"
  - "[[../29_results_and_evidence/RESULTS_INDEX.md]]"
---

# Research Positioning (Current State - Diagnostic Reframing)

## What the Project Empirically Proves & Claims

1. **Kinematic Primacy & Visual Redundancy (RQ1):**
   - Evaluated across 9,928 clean instances (SoccerTrack v2).
   - In multimodal fusion ($B_3$), temporal shuffling of video frames produces near-zero degradation ($-0.8\%$), whereas temporal shuffling of state coordinates induces immediate collapse ($-14.3\%$).
   - High-dimensional broadcast video acts as a static pitch-context anchor; $>95\%$ of predictive momentum is governed solely by 2D player tracking kinematics.

2. **The Relational Scale-Dominance Trap (RQ2):**
   - Flat pairwise relational expansion ($B_4$) regresses significantly below non-relational fusion ($B_3$: $0.1347 \to 0.1229$, paired $t$-test $p = 0.0191$, Wilcoxon $p = 0.0195$).
   - Root cause diagnosed: 462 pairwise interaction vectors ($1,848$ dimensions) overwhelm the 88-dimensional player coordinate state, causing gradient updates to be dominated by high-frequency noise from distant, non-interacting players.

3. **Methodological Resolution (Regularization):**
   - Applying relation-branch dropout ($p=0.4$) filters out redundant off-ball interactions, elevating performance from $0.1121 \to 0.1497$ $\text{mAP}_{10}$.

4. **Action-Specific Structural Divergence:**
   - Open-pitch actions (`PASS`, `HEADER`) suffer from dense relational modeling ($-0.018$ delta).
   - Compact convergence actions (`DRIVE`, `TACKLE`) benefit from relational inductive biases. Fully connected graphs are physically mismatched to open-field broadcast sports.

---

## Target Venues & Submission Formats
See detailed venue portfolio and submission roadmap in [[../11_publication/PUBLICATION_STATUS.md]].
- **Tier 1 Conferences / Workshops:** CVSports @ CVPR, MMSports @ ACM Multimedia.
- **Tier 2 Sports AI / Data Mining:** MLSA @ ECML-PKDD, MIT Sloan Sports Analytics Conference.
- **Tier 3 Archival Journals:** IEEE Transactions on Games, Applied Intelligence (Springer Q2/Q1).
