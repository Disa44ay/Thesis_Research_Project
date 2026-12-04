---
type: publication-positioning
status: locked
related:
  - "[[../10_writing/latex/main.tex]]"
  - "[[../11_publication/PUBLICATION_STATUS.md]]"
  - "[[../29_results_and_evidence/RESULTS_INDEX.md]]"
---

# Research Positioning (Current State - Diagnostic Reframing)

## What the Project Claims

1. **Modality use (RQ2):**
   - Evaluated across 9,928 windows (SoccerTrack v2).
   - Removing the video costs 15.6% mAP10, but replacing it with a nearby window's video costs only 0.8%; replacing the game state costs 14.3%. Video works as general scene context; the moment-specific information comes from the game state.

2. **Relation encoding (RQ3):**
   - The 5-fold ceiling is p = 0.0625; in a separate 9-fold leave-one-match-out experiment with matched normalization, B4 is significantly worse than B3 (t-test p = 0.0191) and than B5 (p = 0.0119); B3 vs B5 is not significant. The mechanism is not isolated.
   - Relational scale (595 pairs × 3 = 1,785 values) is a candidate explanation only.

3. **Relation-Branch Dropout:**
   - Relation-branch dropout at rate 0.4 improves B4 on 8 of 9 held-out matches (0.1229 → 0.1374 mAP10, paired t p = 0.028, exact Wilcoxon p = 0.055) and brings it to the level of B3 and B5, not above.

4. **Class-level differences:**
   - No overall gain at this model scale (~1.5M parameters); DRIVE and TACKLE gain under both scorers.
   - PASS falls under the main protocol; B4 rises under the official scorer.

---

## Target Venues & Submission Formats
See detailed venue portfolio and submission roadmap in [[../11_publication/PUBLICATION_STATUS.md]].
- **Tier 1 Conferences / Workshops:** CVSports @ CVPR, MMSports @ ACM Multimedia.
- **Tier 2 Sports AI / Data Mining:** MLSA @ ECML-PKDD, MIT Sloan Sports Analytics Conference.
- **Tier 3 Archival Journals:** IEEE Transactions on Games, Applied Intelligence (Springer Q2/Q1).
