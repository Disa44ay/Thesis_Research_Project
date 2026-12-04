# 20-Minute B.Sc. Thesis Defense: Spoken Presentation Script

**Title:** Positions Over Pixels? What a Fused Model Uses to Anticipate Football Actions  
**Pacing:** Exactly 20 Minutes (100–130 words per minute)  
**Tone:** Confident, diagnostic, evidence-first, scientifically rigorous.

---

### Slide 1: Title & Framing (Target Time: 0:00 - 1:00 | ~120 words)
> *"Good morning, respected members of the committee, advisor, and colleagues. Today I am presenting my thesis: 'Positions Over Pixels? What a Fused Model Uses to Anticipate Football Actions.'*
> 
> *In applied machine learning, the default intuition is often 'more is better'—more modalities, heavier backbones, and dense graph neural networks. When architectures fail to outperform simple baselines, researchers often apologize or reach for larger models.*
> 
> *This study checks which data problems must be fixed, what a fused anticipation model uses from each input, and whether the way player relations are encoded matters, on SoccerTrack v2. Across 9,928 instances."*

---

### Slide 2: The Action Anticipation Challenge (Target Time: 1:00 - 2:30 | ~180 words)
> *"To understand the core problem, we must distinguish Action Spotting from Action Anticipation.*
> 
> *Action spotting is retrospective: detecting an event at time $t_0$, after the ball has already been struck or the referee has blown the whistle. Here, salient visual cues like contact or ball deformation make the task relatively tractable.*
> 
> *In contrast, Ball Action Anticipation predicts actions before they occur. From the last 30 seconds of the match, the model predicts every ball action in the next 5 seconds.*
> 
> *This leads to our research questions:*
> * *RQ2: What does a model that combines video and game state actually use from each input: information about the current moment, or only general context?*
> * *RQ3: Does adding player-to-player relations help, and does the answer depend on how they are encoded?"*

---

### Slide 3: Dataset Rigor & Pre-Flight Protocols (Target Time: 2:30 - 4:00 | ~180 words)
> *"Before evaluating any architecture, experimental integrity must be guaranteed.*
> 
> *We conducted our study on SoccerTrack v2: 9 matches, 18 halves and 9,928 cleaned windows, pinned at commit `325bd4c5`.*
> 
> *Before training we audited every half:*
> *First, timing. The video start offset is about 1 s in 14 of 20 halves and absent in 6, so each half is aligned on the video's own frame clock. On two halves, image sharpness inside the game-state player boxes peaks at zero shift. Two night halves still look misaligned.*
> *Second, cleaning. A player cell is masked if it lies more than 5 m beyond a pitch line, or if it is outside the pitch (by more than one grid cell) while its team has more than 11 players present. A frame is flagged if a team is left with 8 or fewer players, or fewer than 20 remain in total. Windows with a flagged frame are dropped (44 of 9,972); frames are never deleted.*
> *Third, one match. Match 132831 is excluded because two of its calibration keypoints are swapped."*

---

### Slide 4: Controlled Baseline Spectrum (Target Time: 4:00 - 5:30 | ~170 words)
> *"To isolate inductive biases, we constructed a strictly controlled spectrum of six architectures, $B_0$ through $B_5$. Crucially, all learned models use the same 150-step window, optimizer, learning rate and loss.*
> 
> * $B_0$ represents the empirical statistical floor—the prior distribution of action classes.*
> * $B_1$ is the visual-only baseline, using frozen ResNet-18 features and one linear layer per time step.*
> * $B_2$ is the state-only baseline, consuming each player's position and velocity.*
> * $B_3$ is multimodal fusion, combining visual features and coordinates through an intermediate bottleneck.*
> * $B_4$ adds flat pair features (distance, same team, relative speed), 595 pairs × 3 = 1,785 values.*
> * And $B_5$ adds attention over player positions and velocities."*
> 
> *This structure allows us to pinpoint exactly where performance gains or penalties originate."*

---

### Slide 5: Benchmark Results: The Multimodal Paradox (Target Time: 5:30 - 7:30 | ~220 words)
> *"Looking at the main 5-fold grouped cross-validation benchmark, all informed models comfortably beat the $0.0677$ prior floor by nearly two-fold.*
> 
> *However, the results immediately expose a counter-intuitive paradox:*
> *First, the unimodal state-only model, $B_2$, achieves the highest overall $\text{mAP}_{10}$ at $0.1350$, ahead of both multimodal fusion ($B_3: 0.1334$) and the attention model ($B_5: 0.1285$).*
> *Second, adding flat pairwise relations in $B_4$ does not help: $B_4$ scores $0.1258$, just below the visual baseline ($B_1: 0.1270$).*
> 
> *At this point, a committee member might ask about statistical significance. In a 5-fold cross-validation scheme, the minimum possible two-tailed Wilcoxon $p$-value is $(0.5)^4 = 0.0625$, which mathematically cannot drop below $\alpha = 0.05$. We disclose this limitation openly.*
> 
> *To establish statistical rigor, we scaled to an $n=9$ match-level bootstrap protocol across 10,000 resamples. Under this protocol, the 95% bootstrap confidence intervals for $(B_2 - B_1)$ and $(B_3 - B_1)$ strictly exclude zero. The advantage of state over video is consistent in direction but not statistically confirmed.*
> 
> *This benchmark raises two vital diagnostic questions that occupy the rest of this defense: Why didn't video provide an additive boost, and why did flat pairwise relations not help?"*

---

### Slide 6: What the Model Uses From Each Input (Target Time: 7:30 - 9:30)
> *"We ran two probes on the trained models: removing an input, and replacing it with the input of a nearby window.*
> 
> *Removing the video costs 15.6% mAP10, but replacing it with a nearby window's video costs only 0.8%; replacing the game state costs 14.3%. Video works as general scene context; the moment-specific information comes from the game state."*

---

### Slide 7: Removing Players Step by Step (Target Time: 9:30 - 11:30)
> *"We then removed a growing share of the players from the game state, at test time.
> 
> *B2 and B3 stay roughly level up to half of the players and then fall. B1, which never reads the game state, stays flat, which confirms that the test changes only the game state.*
> 
> *The models use the content of the game state, not only whether it is present."*

---

### Slide 8: Relation Encoding (Target Time: 11:30 - 13:30)
> *"The 5-fold ceiling is p = 0.0625; in a separate 9-fold leave-one-match-out experiment with matched normalization, B4 is significantly worse than B3 (t-test p = 0.0191) and than B5 (p = 0.0119); B3 vs B5 is not significant. The mechanism is not isolated.*
> 
> *In the nine-match test B5 reaches 0.1409, B3 0.1347 and B4 0.1229. Relational scale (595 pairs × 3 = 1,785 values) is a candidate explanation only."*

---

### Slide 9: Relation-Branch Dropout (Target Time: 13:30 - 15:00)
> *"We then added dropout to the relation branch of B4. Rate 0.4 was chosen on a single screening fold.*
> *Relation-branch dropout at rate 0.4 improves B4 on 8 of 9 held-out matches (0.1229 → 0.1374 mAP10, paired t p = 0.028, exact Wilcoxon p = 0.055) and brings it to the level of B3 and B5, not above.*
> *The mechanism is not isolated."*

---

### Slide 10: Class-Level Differences (Target Time: 15:00 - 16:30)
> *"No overall gain at this model scale (~1.5M parameters); DRIVE and TACKLE gain under both scorers.*
> *PASS falls under the main protocol; B4 rises under the official scorer."*

---

### Slide 11: Limits of the Evidence (Target Time: 16:30 - 18:30)
> * 9 university-level matches of one dataset; accuracy was still rising at 100% of the training matches.
> * One frozen ResNet-18 backbone, and each model was trained once per fold.
> * The removal and replacement probes were run on models trained before input normalization was added.
> * B4 and B5 differ in both input and encoder; the cause of B4's weaker result is not isolated.
> * The dropout rate was chosen on a fold that shares two matches with the nine validation folds.

---

### Slide 12: Conclusion & Q&A (Target Time: 18:30 - 20:00 | ~150 words)
> *"In conclusion, this thesis has provided:*
> *A finding on inputs: Removing the video costs 15.6% mAP10, but replacing it with a nearby window's video costs only 0.8%; replacing the game state costs 14.3%. Video works as general scene context; the moment-specific information comes from the game state.*
> *A finding on relations: The 5-fold ceiling is p = 0.0625; in a separate 9-fold leave-one-match-out experiment with matched normalization, B4 is significantly worse than B3 (t-test p = 0.0191) and than B5 (p = 0.0119); B3 vs B5 is not significant. The mechanism is not isolated.*
> *A follow-up experiment: Relation-branch dropout at rate 0.4 improves B4 on 8 of 9 held-out matches (0.1229 → 0.1374 mAP10, paired t p = 0.028, exact Wilcoxon p = 0.055) and brings it to the level of B3 and B5, not above.*
> *And an open-source, fully reproducible experimental benchmark pinned to verified dataset checksums.*
> 
> *All code, LaTeX manuscripts, vector figures, and audit logs are archived and fully verifiable.*
> 
> *I want to thank my advisor, the defense committee, and my peers for their invaluable support. I now welcome your questions."*
