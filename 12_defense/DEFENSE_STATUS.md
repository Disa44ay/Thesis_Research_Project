# Thesis Defense Status

**Status:** Locked & Prepared (Ready for Defense Rehearsal)  
**Updated:** 2026-11-06  
**Framing:** Causal & Diagnostic Empirical Study of Multimodal Sports Anticipation

---

## 1. Locked Defense Narrative
Defense preparation is locked around a publication-grade diagnostic framing:
* **Title:** State Over Pixels? Data Pitfalls, Modality Use and Relation Encoding for Ball Action Anticipation in Football
* **Problem Statement:** Short-horizon ball action anticipation ($\tau \in [0.5\text{s}, 1.5\text{s}]$) on SoccerTrack v2 (9,928 instances).
* **Core Discoveries:**
  1. *Inputs:* Removing the video costs 15.6% mAP10, but replacing it with a nearby window's video costs only 0.8%; replacing the game state costs 14.3%. Video works as general scene context; the moment-specific information comes from the game state.
  2. *Relations:* The 5-fold ceiling is p = 0.0625; in a separate 9-fold leave-one-match-out experiment with matched normalization, B4 is significantly worse than B3 (t-test p = 0.0191) and than B5 (p = 0.0119); B3 vs B5 is not significant. The mechanism is not isolated. Relation-branch dropout at rate 0.4 improves B4 on 8 of 9 held-out matches (0.1229 → 0.1374 mAP10, paired t p = 0.028, exact Wilcoxon p = 0.055) and brings it to the level of B3 and B5, not above.
  3. *Classes:* No overall gain at this model scale (~1.5M parameters); DRIVE and TACKLE gain under both scorers. PASS falls under the main protocol; B4 rises under the official scorer.

---

## 2. Core Defense Deliverables in this Directory
* [`DEFENSE_COCKPIT_CHEAT_SHEET.md`](DEFENSE_COCKPIT_CHEAT_SHEET.md): 1-Page printable quick-reference with master results table, core numbers, and statistical ceilings.
* [`DEFENSE_SLIDES_BLUEPRINT.md`](DEFENSE_SLIDES_BLUEPRINT.md): 12-slide presentation structure with 20-minute pacing guide.
* [`DEFENSE_REHEARSAL_SCRIPT.md`](DEFENSE_REHEARSAL_SCRIPT.md): Verbatim, word-for-word spoken transcript with timing checkpoints (~100–130 wpm) for the 20-minute presentation.
* [`defense_presentation.html`](defense_presentation.html): Standalone, browser-ready interactive slide deck with embedded SVG figures, timer, and speaker notes (`N`).
* [`anticipation_visualizer.html`](anticipation_visualizer.html): Interactive 2D pitch radar visualizer an illustrative drawing of all-pair and ball-radius graphs, not model output.
* [`mock_defense_simulator.html`](mock_defense_simulator.html): Interactive browser-based examiner Q&A simulator with self-grading and word-for-word rebuttals.
* [`defense_presentation.tex`](defense_presentation.tex): Academic LaTeX Beamer presentation deck ready for Overleaf PDF compilation.
* [`EXAMINER_QA_PLAYBOOK.md`](EXAMINER_QA_PLAYBOOK.md): Word-for-word responses for committee trap questions (statistical limits, backbone choice, relation encoding, GSR synchronization).

---

## 3. Defense Committee Strategy
* **Computer Vision Panelists:** Anchor on Figure 1: Removing the video costs 15.6% mAP10, but replacing it with a nearby window's video costs only 0.8%; replacing the game state costs 14.3%. Video works as general scene context; the moment-specific information comes from the game state.
* **Sports Analytics Panelists:** Anchor on Gate E, Rule R4, and the homography cross-projection check confirming sub-second temporal alignment.
* **Machine Learning / Statistics Panelists:** Pre-register the $n=5$ fold Wilcoxon ceiling ($p=0.0625$), emphasize match-level bootstrap CIs, and highlight the statistically significant $n=9$ diagnostic finding ($p = 0.0191$).
