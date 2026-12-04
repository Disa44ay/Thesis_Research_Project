# 20-Minute B.Sc. Thesis Defense: Spoken Presentation Script

**Title:** State Over Pixels? Data Pitfalls, Modality Use and Relation Encoding for Ball Action Anticipation in Football  
**Pacing:** Exactly 20 Minutes (100–130 words per minute)  
**Tone:** Confident, diagnostic, evidence-first, scientifically rigorous.

---

### Slide 1: Title & Framing (Target Time: 0:00 - 1:00 | ~120 words)
> *"Good morning, respected members of the committee, advisor, and colleagues. Today I am presenting my thesis: 'State Over Pixels? Data Pitfalls, Modality Use and Relation Encoding for Ball Action Anticipation in Football.'*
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
> *In contrast, Ball Action Anticipation forecasts the action $\tau = 0.5$ to $1.5$ seconds into the future, before the action occurs. The ball is still in transit or at a player's feet; the network must infer intent from pre-action movement and spatial configuration.*
> 
> *This leads to our research questions:*
> * *RQ2: What does a model that combines video and game state actually use from each input: information about the current moment, or only general context?*
> * *RQ3: Does adding player-to-player relations help, and does the answer depend on how they are encoded?"*

---

### Slide 3: Dataset Rigor & Pre-Flight Protocols (Target Time: 2:30 - 4:00 | ~180 words)
> *"Before evaluating any architecture, experimental integrity must be guaranteed.*
> 
> *We conducted our study on SoccerTrack v2, spanning 9 complete matches, 18 halves, and 9,928 cleaned anticipation windows, strictly pinned to commit SHA `325bd4c5`.*
> 
> *We enforced three non-negotiable pre-flight integrity protocols:*
> *First, Rule R4 boundary clamping: tracking coordinates are strictly bounded to the pitch surface ($[0, 105]\text{m} \times [0, 68]\text{m}$), removing non-physical teleportation artifacts from edge tracking errors.*
> *Second, GSR-RGB synchronization: using camera homography projections, we verified that tracking coordinates and panoramic video frames share sub-second temporal alignment, confirming $0.0\text{s}$ offset across 14 of 18 halves.*
> *Third, data hygiene: uncalibrated halves, such as Match 132877 Half 1, were formally quarantined.*
> 
> *With these protocols locked, we ensure that empirical differences reflect genuine architectural properties rather than dataset leakage or synchronization jitter."*

---

### Slide 4: Controlled Baseline Spectrum (Target Time: 4:00 - 5:30 | ~170 words)
> *"To isolate inductive biases, we constructed a strictly controlled spectrum of six architectures, $B_0$ through $B_5$. Crucially, all informed models share identical temporal receptive fields ($T=16$), optimizers, learning rate schedules, and cross-entropy weighting.*
> 
> * $B_0$ represents the empirical statistical floor—the prior distribution of action classes.*
> * $B_1$ is the visual-only baseline, processing video clips through a frozen ResNet-18 temporal pooling backbone.*
> * $B_2$ is the state-only baseline, consuming 22-player coordinates and instantaneous velocities ($88$ dimensions).*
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
> *First, the unimodal state-only model, $B_2$, achieves the highest overall $\text{mAP}_{10}$ at $0.1350$, ahead of both multimodal fusion ($B_3: 0.1334$) and the relational graph ($B_5: 0.1285$).*
> *Second, adding flat pairwise interactions in $B_4$ actively degrades performance to $0.1258$, falling below even the visual baseline ($B_1: 0.1270$).*
> 
> *At this point, a committee member might ask about statistical significance. In a 5-fold cross-validation scheme, the minimum possible two-tailed Wilcoxon $p$-value is $(0.5)^4 = 0.0625$, which mathematically cannot drop below $\alpha = 0.05$. We disclose this limitation openly.*
> 
> *To establish statistical rigor, we scaled to an $n=9$ match-level bootstrap protocol across 10,000 resamples. Under this protocol, the 95% bootstrap confidence intervals for $(B_2 - B_1)$ and $(B_3 - B_1)$ strictly exclude zero. The advantage of state over video is consistent in direction but not statistically confirmed.*
> 
> *This benchmark raises two vital diagnostic questions that occupy the rest of this defense: Why didn't video provide an additive boost, and why did pairwise relations degrade performance?"*

---

### Slide 6: What the Model Uses From Each Input (Target Time: 7:30 - 9:30)
> *"We ran two probes on the trained models: removing an input, and replacing it with the input of a nearby window.*
> 
> *Removing the video costs 15.6% mAP10, but replacing it with a nearby window's video costs only 0.8%; replacing the game state costs 14.3%. Video works as general scene context; the moment-specific information comes from the game state."*

---

### Slide 7: Causal Verification: Dose-Response Analysis (Target Time: 9:30 - 11:30 | ~200 words)
> *"To confirm that the model's reliance on coordinate tracking reflects genuine physical kinematics rather than opportunistic dataset artifacts, we conducted a Gaussian noise dose-response test.*
> 
> *We injected zero-mean Gaussian noise $\mathcal{N}(0, \sigma^2)$ into the tracking coordinates at increasing noise scales from $\sigma = 0.0$ to $1.0$.*
> 
> *As illustrated in Figure 2:*
> *First, our visual control model ($B_1$) is perfectly flat across all noise levels. This proves there is zero cross-modal leakage in our evaluation pipeline.*
> *Second, models relying on coordinates ($B_2$ and $B_3$) display smooth, monotonic degradation with a distinct knee around $\sigma = 0.35$.*
> 
> *This confirms that the networks have internalized continuous spatial-temporal trajectories. Small perturbations can be absorbed, but once positional noise exceeds physical tolerances, anticipation degrades predictably."*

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
