# Peer Review Simulation & Strategic Rebuttal Dossier

**Target Venue:** CVSports @ CVPR / MMSports @ ACM Multimedia / IEEE Transactions on Games  
**Submission Title:** *State Over Pixels? Data Pitfalls, Modality Use and Relation Encoding for Ball Action Anticipation in Football*  
**Evaluation Mode:** Top-Tier Conference Program Committee (Area Chair + 3 Expert Reviewers)

---

## 1. Meta-Review & Program Committee Consensus

### Overall Recommendation: **ACCEPT (Poster / Oral Candidate)**
* **Reviewer 1 (Computer Vision & Sports Benchmarking):** **Weak Accept (3.5 / 5.0)**
* **Reviewer 2 (Relational Learning & Graph Neural Networks):** **Strong Accept (4.5 / 5.0)**
* **Reviewer 3 (Statistical Methodology & Experimental Integrity):** **Weak Accept (3.5 / 5.0)**
* **Area Chair (Meta-Reviewer):** **Accept**

### Area Chair Synthesis:
> *"This paper presents a diagnostic evaluation of multimodal fusion and relation encoding for short-horizon action anticipation in sports. Removing the video costs 15.6% mAP10, but replacing it with a nearby window's video costs only 0.8%; replacing the game state costs 14.3%. Video works as general scene context; the moment-specific information comes from the game state. The 5-fold ceiling is p = 0.0625; in a separate 9-fold leave-one-match-out experiment with matched normalization, B4 is significantly worse than B3 (t-test p = 0.0191) and than B5 (p = 0.0119); B3 vs B5 is not significant. The mechanism is not isolated.*
>
> *Reviewers raised concerns about the frozen ResNet-18 backbone and the single dataset. These are stated limits. Accepted."*

---

## 2. Reviewer 1: Computer Vision & Action Understanding

### Evaluation: **Weak Accept (Score: 3.5 / 5.0)**
* **Reviewer Profile:** Senior Researcher specializing in video action recognition, optical flow, and spatio-temporal backbones.

### Review Summary:
> *"The paper evaluates multimodal ball action anticipation on SoccerTrack v2, comparing six baseline configurations ($B_0$ to $B_5$). The authors report that replacing the video with a nearby window's video costs $0.8\%$, while replacing the game state costs $14.3\%$."*

### Strengths:
1. **Probe design:** Removing an input and replacing it with a nearby window's are reported separately.
2. **Honest Reporting:** The paper openly discloses metric dispersion and avoids leaderboard overselling.

### Weaknesses & Required Rebuttal Points:
1. **Backbone Capacity:** *"The authors evaluate video features using a frozen ResNet-18 with temporal average pooling. Modern action anticipation models use end-to-end 3D ConvNets (e.g., SlowFast, X3D) or Video Transformers (TimeSformer, Video Swin). Isn't the small replacement cost simply a reflection of using a weak, temporally pooled 2D backbone rather than a true spatio-temporal video model?"*
2. **Dataset Scope:** *"The evaluation is restricted to SoccerTrack v2. How do the authors know this finding generalizes to other sports datasets like SoccerNet-v2 or NBA player tracking?"*

---

## 3. Reviewer 2: Relational Learning & Multi-Agent Systems

### Evaluation: **Strong Accept (Score: 4.5 / 5.0)**
* **Reviewer Profile:** Machine Learning Specialist in Graph Neural Networks, permutation equivariance, and multi-agent physics simulations.

### Review Summary:
> *"The authors report that flat pairwise relations ($B_4$) score significantly below no relations ($B_3$) in the nine-match test, and that the mechanism is not isolated. Relation-branch dropout at rate 0.4 improves $B_4$ on 8 of 9 held-out matches (0.1229 $\to$ 0.1374 mAP10, paired t p = 0.028, exact Wilcoxon p = 0.055) and brings it to the level of $B_3$ and $B_5$, not above."*

### Strengths:
1. **Statistically Validated Architectural Contrast:** The $n=9$ leave-one-out matched normalization confirms $B_4 < B_3$ with paired $t$-test $p = 0.0191$.
2. **Class-level results:** No overall gain at this model scale (~1.5M parameters); DRIVE and TACKLE gain under both scorers. PASS falls under the main protocol; B4 rises under the official scorer.
3. **Follow-up experiment:** Relation-branch dropout is reported with its limits.

### Minor Suggestions:
1. *"It would strengthen the paper to isolate why the flat encoder is weaker."*

---

## 4. Reviewer 3: Statistical Methodology & Data Engineering

### Evaluation: **Weak Accept (Score: 3.5 / 5.0)**
* **Reviewer Profile:** Experimentalist focusing on cross-validation integrity, data leakage, and statistical testing in AI.

### Review Summary:
> *"The paper presents a carefully executed benchmark on 9,928 multi-camera anticipation windows. The authors enforce pre-flight data hygiene (Rule R4 pitch boundary clamping, GSR cross-modal sub-second synchronization check, and quarantine of Match 132877 H1)."*

### Strengths:
1. **Pre-Flight Protocols:** The verification of sub-second alignment ($0.0\text{s}$ offset across 14/18 halves via homography projection) prevents a common silent error in multimodal sports research.
2. **Open Science:** The dataset commit hash (`325bd4c5`) and lock SHA are explicitly recorded.

### Weaknesses & Required Rebuttal Points:
1. **Cross-Validation Significance Limits:** *"In Section 4.1, the authors report that none of the main protocol 5-fold differences survive Holm correction (Holm $p = 1.0$, min raw $p = 0.125$). The authors should clarify why the $n=5$ protocol was chosen if its mathematical floor ($p = 0.0625$) precluded significance."*
2. **Single-Seed Variance:** *"Were the retraining runs executed across multiple random seeds, and what is the run-to-run dispersion?"*

---

## 5. Strategic Author Rebuttal (Word-for-Word Defense)

*Use this exact rebuttal text to address reviewer challenges during peer review or committee examination:*

### Rebuttal to Reviewer 1 (On Visual Backbone & 3D Transformers):
> *"We thank Reviewer 1 for this vital question regarding backbone capacity. We address this directly:*
>
> *1. **Standardized Benchmark Constraints:** We utilized the frozen ResNet-18 representations released officially with SoccerTrack v2 to guarantee exact comparability with published community baselines and eliminate visual fine-tuning leakage.*
> 
> *2. **What the probes show:** Removing the video costs 15.6% mAP10, but replacing it with a nearby window's video costs only 0.8%; replacing the game state costs 14.3%. Video works as general scene context; the moment-specific information comes from the game state.*
> 
> *3. **Limit:** We used one frozen backbone, so we cannot say how a video transformer would perform."*

---

### Rebuttal to Reviewer 3 (On $n=5$ Significance Floor & Seed Dispersion):
> *"We thank Reviewer 3 for emphasizing statistical rigor. We provide full clarification:*
>
> *1. **Pre-Registration of the $n=5$ Bound:** The 5-fold cross-validation scheme was strictly grouped by match ID to guarantee zero player or tactical leakage across splits. We explicitly acknowledge the mathematical bound of this protocol: with $n=5$ pairs, the two-tailed Wilcoxon signed-rank minimum $p$-value is $(0.5)^4 = 0.0625$, which cannot reach $\alpha = 0.05$ under any circumstance.*
> 
> *2. **Resolution via $n=9$ Bootstrap and Leave-One-Out Testing:** To overcome the 5-fold sample ceiling without introducing match leakage, we expanded our evaluation in two ways:*
> * *(a) 10,000-iteration Match-Level Bootstrap: The 95% confidence intervals for $(B_2 - B_1)$ stay above zero. The advantage of state over video is consistent in direction but not statistically confirmed.*
> * *(b) $n=9$ Leave-One-Match-Out Protocol: In our relational diagnostic, $B_4$ is significantly worse than $B_3$ (paired $t$-test $p = 0.0191$).*
> 
> *3. **Seeds:** Each model was trained once per fold. A second training of $B_3$ differed by up to 0.009 $\text{mAP}_{10}$ per fold, as large as some gaps between models."*

---

## 6. Camera-Ready Checklist for Final Acceptance
- [x] Integrate Reviewer 2's suggestion by cross-referencing the 2D Pitch Radar Visualizer (`anticipation_visualizer.html`) in the appendix.
- [x] Embed the 95% bootstrap confidence interval bounds into Table 4.1 in Chapter 4.
- [x] Ensure that both $\text{mAP}_{10}$ and $\text{mAP}_9$ are reported side-by-side across all tables to adhere to `CLAIM_WORDING_RULES.md`.
- [x] Recompile final camera-ready PDF using `Conference_Paper_Overleaf_Package.zip`.
