# Academic announcement post drafts (LinkedIn, Twitter/X and ResearchGate)

*Drafts only. Post them only after the thesis defense, or after a paper is submitted. Before posting, fill in the bracketed parts and change the first sentence if you are announcing a submission rather than a defense.*

Rewritten 2026-11-08 against [[14_decisions/2026-11-08 - Final Title And Research Questions]].

**What the previous version got wrong:**
- It was written as one person who had already defended a Master's thesis.
- It claimed ">95% of predictive momentum".
- It said "462 dyads / 88 dimensions"; the real relation input is 595 pairs × 3 = 1,785 values.
- It gave scale dominance as the established cause, and presented dropout as a confirmed fix.
- It said "multi-camera" video; SoccerTrack v2 uses one fixed panoramic camera.
- It claimed a PASS drop of −0.018, which no source supports.
- It claimed open-source repos and demos that are not verified.

---

## 1. LinkedIn post

**Headline:** Our B.Sc. thesis: *State Over Pixels? Data Pitfalls, Modality Use and Relation Encoding for Ball Action Anticipation in Football*

We have [completed and defended] our B.Sc. thesis in Computer Science & Engineering at **East Delta University (EDU)**, supervised by **Sabbir Al Ahsan**. The team: Abdullah Abu Sayeed, Lazima Anwar Mishfa and Tanvir Haider Tamim.

Our question: when a model predicts the next football actions from both video and player tracking data, what does it actually use? And what has to be fixed in the data first?

We built a controlled ladder of six models on SoccerTrack v2 (9 matches, 9,928 windows) and tested each input directly.

**What we found**
1. **Fix the data first.** In the video stream, a 1-second start offset appeared in 14 of 20 halves but not in the other 6, and about 10 seconds were missing at the end of 10 of 20 halves. The ball track also points at the next event, so we left it out to avoid leaking the answer.
2. **What the model uses from each input.** Removing the video costs 15.6% mAP10, but replacing it with a nearby window's video costs only 0.8%; replacing the game state costs 14.3%. Video works as general scene context; the moment-specific information comes from the game state.
3. **How relations are encoded decides whether they help.** With the same player-pair information, a flat encoder was significantly worse than both no relations and an attention encoder in a 9-match test (p < 0.02). The attention encoder was not significantly different from no relations.

**What we would tell other researchers**
- Check video and tracking alignment per half before trusting any fusion result.
- Remove and replace each input separately to see what your model really uses.
- Don't conclude "relations don't help" from a flat baseline.

**Limits:** one dataset, a frozen ResNet-18 backbone, a single seed, and small models (1.35–1.59M parameters). Relation-branch dropout at rate 0.4 improves B4 on 8 of 9 held-out matches (0.1229 → 0.1374 mAP10, paired t p = 0.028, exact Wilcoxon p = 0.055) and brings it to the level of B3 and B5, not above.

Thanks to our supervisor Sabbir Al Ahsan and the CSE faculty at EDU. [Add the Board of Examiners after the defense.]

[Link to thesis or paper, once public]

#SportsAnalytics #ComputerVision #MachineLearning #Football #EastDeltaUniversity

---

## 2. Twitter / X thread

**1/5** Does a football anticipation model that sees both video and player tracking actually use both? In our B.Sc. thesis we tested this on SoccerTrack v2 (9 matches, 9,928 windows) with six controlled models. 🧵

**2/5** First, the data. In the video stream, a 1-second start offset appeared in 14 of 20 halves, and about 10 s were missing at the end of 10 of 20. The ball track points at the next event, so we excluded it to avoid label leakage.

**3/5** Removing the video costs 15.6% mAP10. Replacing it with a nearby window's video costs only 0.8%. Replacing the game state costs 14.3%. Video works as general scene context. [Attach the modality perturbation figure]

**4/5** Same player-pair information, two encoders: the flat encoder is significantly worse than both no relations and an attention encoder in a 9-match test (p < 0.02). Encoding matters more than whether relations are included at all.

**5/5** Limits: one dataset, a frozen backbone, a single seed. Relation-branch dropout at rate 0.4 improves B4 on 8 of 9 held-out matches (0.1229 → 0.1374 mAP10, paired t p = 0.028, exact Wilcoxon p = 0.055) and brings it to the level of B3 and B5, not above. [Link]

---

## 3. ResearchGate summary

**Title:** State Over Pixels? Data Pitfalls, Modality Use and Relation Encoding for Ball Action Anticipation in Football
**Authors:** Abdullah Abu Sayeed, Lazima Anwar Mishfa, Tanvir Haider Tamim; supervisor Sabbir Al Ahsan
**Institution:** Department of Computer Science & Engineering, East Delta University

**Short abstract:**

We study ball action anticipation in football on SoccerTrack v2: from 30 s of match history, predict every ball action in the next 5 s (9 matches, 9,928 windows). We compare video, player game state and two relation encoders using a controlled ladder of six models, B0 to B5.

First, we audit the data. In the video stream, a 1-second start offset occurs in 14 of 20 halves and about 10 s of tail video is missing in 10 of 20 halves. The ball track would leak the next event, so it is excluded.

Removing the video costs 15.6% mAP10, but replacing it with a nearby window's video costs only 0.8%; replacing the game state costs 14.3%. Video works as general scene context; the moment-specific information comes from the game state. With the same positions and velocities, a flat relation encoder is significantly worse than both a no-relation model and an attention encoder in a 9-match leave-one-out test (p < 0.02).

The game state comes from a commercial tracking provider and was not audited for accuracy. All results are scoped to one dataset, a frozen ResNet-18 and a single seed.
