# B.Sc. Thesis Submission Memo & Executive Summary

**To:** Thesis Supervisor & Department Evaluation Committee  
**From:** [Your Name] (ID: [Your Student ID])  
**Date:** November 6, 2026  
**Subject:** Final Submission of B.Sc. Thesis & Publication Strategy  
**Thesis Title:** *State Over Pixels? Data Pitfalls, Modality Use and Relation Encoding for Ball Action Anticipation in Football*

---

## 1. Executive Summary & Core Motivation

In recent sports analytics and computer vision literature, it is widely assumed that combining high-dimensional broadcast video, 2D player tracking coordinates, and dense relational Graph Neural Networks (GNNs) produces strictly monotonic performance improvements.

This study checks which data problems must be fixed, what a fused anticipation model uses from each input, and whether the way player relations are encoded matters, on SoccerTrack v2. It covers 9,928 windows.

1. **Modality use (RQ2):**
   - Removing the video costs 15.6% mAP10, but replacing it with a nearby window's video costs only 0.8%; replacing the game state costs 14.3%. Video works as general scene context; the moment-specific information comes from the game state.
2. **Relation encoding (RQ3):**
   - The 5-fold ceiling is p = 0.0625; in a separate 9-fold leave-one-match-out experiment with matched normalization, B4 is significantly worse than B3 (t-test p = 0.0191) and than B5 (p = 0.0119); B3 vs B5 is not significant. The mechanism is not isolated.
   - Relational scale (595 pairs × 3 = 1,785 values) is a candidate explanation only.
3. **Relation-branch dropout:**
   - Relation-branch dropout at rate 0.4 improves B4 on 8 of 9 held-out matches (0.1229 → 0.1374 mAP10, paired t p = 0.028, exact Wilcoxon p = 0.055) and brings it to the level of B3 and B5, not above.

---

## 2. University Template Compliance
The thesis manuscript has been fully adapted to the **East Delta University (EDU) Department of Computer Science & Engineering** specification:
- **Geometry & Spacing:** US Letter, 1.5-inch left binding margin, 1.0-inch top/bottom/right margins, Times New Roman double-spaced body font.
- **Official Front Matter:** Outer and inner title pages with the EDU crest, Board of Examiners signature blocks, Declaration, and Acknowledgments.
- **AI Assistance Disclosure:** A formal statement delineating AI usage for code formatting and visualization scripts while asserting student ownership and primary empirical verification.
- **Overleaf Package:** Ready-to-upload archive available at `Thesis_Project/10_writing/EDU_Thesis_Overleaf_Package.zip`.

---

## 3. Defense Preparation & Publication Roadmap
- **Defense Presentation:** Prepared a 12-slide presentation delivered via both an interactive browser deck (`defense_presentation.html`) and an academic LaTeX Beamer deck (`defense_presentation.tex`).
- **Defense Script & Examiner Playbook:** Authored a 20-minute verbatim spoken presentation script (`DEFENSE_REHEARSAL_SCRIPT.md`) and pre-scripted rebuttals to committee trap questions (`EXAMINER_QA_PLAYBOOK.md`).
- **Conference Manuscript:** An 8-page double-column paper draft (`conference_paper.tex`) ready for submission to **CVSports @ CVPR** or **MMSports @ ACM Multimedia**.

---

## 4. Requested Action
I request approval of the current manuscript draft for official printing, distribution to the Board of Examiners, and scheduling of the B.Sc. defense examination.
