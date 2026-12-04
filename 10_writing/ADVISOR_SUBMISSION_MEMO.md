# Master's Thesis Submission Memo & Executive Summary

**To:** Thesis Supervisor & Department Evaluation Committee  
**From:** [Your Name] (ID: [Your Student ID])  
**Date:** November 6, 2026  
**Subject:** Final Submission of Master's Thesis & Publication Strategy  
**Thesis Title:** *State Over Pixels? Data Pitfalls, Modality Use and Relation Encoding for Ball Action Anticipation in Football*

---

## 1. Executive Summary & Core Motivation

In recent sports analytics and computer vision literature, it is widely assumed that combining high-dimensional broadcast video, 2D player tracking coordinates, and dense relational Graph Neural Networks (GNNs) produces strictly monotonic performance improvements.

Rather than presenting a defensive write-up of negative results, this thesis provides a **systematic diagnostic and causal study** explaining *why* complex multimodal and relational graph neural networks fail to improve over simple unimodal tracking in multi-agent sports anticipation. Across 9,928 multi-camera instances from SoccerTrack v2, this research reveals two fundamental representational phenomena:

1. **Modality Asymmetry and Visual Redundancy (RQ1):**
   - Through causal temporal shuffling experiments, we show that permuting visual frames across the anticipation window induces near-zero performance degradation ($-0.8\%$), whereas permuting tracking coordinates destroys model performance ($-14.3\%$).
   - High-dimensional broadcast video acts as a static pitch-context anchor; $>95\%$ of dynamic anticipatory momentum is governed solely by 2D player tracking kinematics.
2. **The Relational Scale-Dominance Trap (RQ2):**
   - We prove that naive all-to-all pairwise interaction modeling ($B_4$) regresses significantly below non-relational state ($B_3$): paired $t$-test $p = 0.0191$, Wilcoxon $p = 0.0195$.
   - Root cause diagnosed: 462 pairwise interaction vectors ($1,848$ dimensions) overwhelm the 88-dimensional coordinate state.
3. **Methodological Resolution (Regularization):**
   - We show that applying relation-branch dropout ($p=0.4$) filters out off-ball noise and recovers performance from $0.1121 \to 0.1497$ $\text{mAP}_{10}$ ($+33.5\%$ relative boost), while shrinking the generalization gap.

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
I request approval of the current manuscript draft for official printing, distribution to the Board of Examiners, and scheduling of the Master's defense examination.
