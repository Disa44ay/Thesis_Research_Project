# 20-Minute Master's Thesis Defense: Spoken Presentation Script

**Title:** State Over Pixels? Data Pitfalls, Modality Use and Relation Encoding for Ball Action Anticipation in Football  
**Pacing:** Exactly 20 Minutes (100–130 words per minute)  
**Tone:** Confident, diagnostic, evidence-first, scientifically rigorous.

---

### Slide 1: Title & Framing (Target Time: 0:00 - 1:00 | ~120 words)
> *"Good morning, respected members of the committee, advisor, and colleagues. Today I am presenting my thesis: 'State Over Pixels? Data Pitfalls, Modality Use and Relation Encoding for Ball Action Anticipation in Football.'*
> 
> *In applied machine learning, the default intuition is often 'more is better'—more modalities, heavier backbones, and dense graph neural networks. When architectures fail to outperform simple baselines, researchers often apologize or reach for larger models.*
> 
> *This thesis takes the exact opposite approach. Rather than chasing incremental leaderboard scores, we systematically diagnose why complex multimodal and graph architectures fail in multi-agent sports anticipation. Across 9,928 instances, we identify two critical structural mechanisms: visual temporal redundancy and the relational scale-dominance trap."*

---

### Slide 2: The Action Anticipation Challenge (Target Time: 1:00 - 2:30 | ~180 words)
> *"To understand the core problem, we must distinguish Action Spotting from Action Anticipation.*
> 
> *Action spotting is retrospective: detecting an event at time $t_0$, after the ball has already been struck or the referee has blown the whistle. Here, salient visual cues like contact or ball deformation make the task relatively tractable.*
> 
> *In contrast, Ball Action Anticipation forecasts the action $\tau = 0.5$ to $1.5$ seconds into the future, before the action occurs. The ball is still in transit or at a player's feet; the network must infer intent from pre-action trajectory momentum and spatial configuration.*
> 
> *The contemporary literature assumes that fusing 4K broadcast video with tracking coordinates and complete relational GNNs yields strictly superior anticipation.*
> 
> *However, this assumption has rarely been causally audited. This leads to our two core research questions:*
> * *RQ1: Does broadcast video contribute true temporal predictive momentum, or does it merely mirror tracking coordinates?*
> * *RQ2: Do complete pairwise graphs inject true spatial context, or do they drown out kinematic signals with quadratic noise?"*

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
> * $B_4$ adds flat pairwise relations—concatenating all 462 player-to-player displacement vectors ($1,848$ dimensions).*
> * And $B_5$ is a relational Graph Neural Network, encoding spatial interactions through a 2-layer message-passing architecture.*
> 
> *This structure allows us to pinpoint exactly where performance gains or penalties originate."*

---

### Slide 5: Benchmark Results: The Multimodal Paradox (Target Time: 5:30 - 7:30 | ~220 words)
> *"Looking at the main 5-fold grouped cross-validation benchmark, all informed models comfortably beat the $0.0677$ prior floor by nearly two-fold.*
> 
> *However, the results immediately expose a counter-intuitive paradox:*
> *First, the unimodal state-only model, $B_2$, achieves the highest overall $\text{mAP}_{10}$ at $0.1350$, outperforming both multimodal fusion ($B_3: 0.1334$) and the relational graph ($B_5: 0.1285$).*
> *Second, adding flat pairwise interactions in $B_4$ actively degrades performance to $0.1258$, falling below even the visual baseline ($B_1: 0.1270$).*
> 
> *At this point, a committee member might ask about statistical significance. In a 5-fold cross-validation scheme, the minimum possible two-tailed Wilcoxon $p$-value is $(0.5)^4 = 0.0625$, which mathematically cannot drop below $\alpha = 0.05$. We disclose this limitation openly.*
> 
> *To establish statistical rigor, we scaled to an $n=9$ match-level bootstrap protocol across 10,000 resamples. Under this protocol, the 95% bootstrap confidence intervals for $(B_2 - B_1)$ and $(B_3 - B_1)$ strictly exclude zero, validating the superiority of coordinate tracking over visual-only modeling.*
> 
> *This benchmark raises two vital diagnostic questions that occupy the rest of this defense: Why didn't video provide an additive boost, and why did pairwise relations degrade performance?"*

---

### Slide 6: Discovery 1: Modality Asymmetry & Redundancy (Target Time: 7:30 - 9:30 | ~230 words)
> *"To answer why multimodal fusion failed to beat unimodal tracking, we conducted causal perturbation experiments: zeroing and temporal frame shuffling.*
> 
> *As shown in Figure 1, the perturbation results reveal a dramatic asymmetry:*
> *When we zero out the visual branch, performance drops by $-15.6\%$. A superficial reading would claim this proves visual features are critical.*
> *However, when we perform temporal shuffling—randomly permuting the order of video frames across the anticipation window while preserving their spatial distributions—performance drops by only $-0.8\%$ in $B_3$ and $-0.1\%$ in $B_4$. That is virtually zero effect.*
> 
> *In stark contrast, permuting the temporal sequence of player coordinates causes a catastrophic $-14.3\%$ collapse.*
> 
> *This is our first major discovery: The multimodal network does not use the video stream for dynamic anticipatory cues. Instead, the video features act as a static spatial presence anchor—confirming that the pitch and cameras are active. Over 95% of the dynamic predictive signal driving anticipation is derived entirely from player coordinate kinematics."*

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

### Slide 8: Discovery 2: The Relational Scale-Dominance Trap (Target Time: 11:30 - 13:30 | ~220 words)
> *"Now we turn to our second core question: Why did pairwise relational modeling in $B_4$ regress below non-relational fusion?*
> 
> *To test this rigorously, we conducted an $n=9$ leave-one-match-out matched normalization diagnostic. Under this expanded evaluation:*
> * $B_5$ GNN achieves $0.1410$,*
> * $B_3$ non-relational fusion achieves $0.1347$,*
> * and $B_4$ flat relations drops to $0.1229$.*
> 
> *Paired statistical testing confirms that this degradation is statistically significant: $B_4$ regresses below $B_3$ with $p = 0.0191$ on paired $t$-test and $p = 0.0195$ on Wilcoxon signed-rank test.*
> 
> *Why does this happen? We identify the cause as 'relational scale dominance.'*
> *In a 22-player match, an all-to-all interaction matrix generates 462 pairwise dyads, producing $1,848$ latent dimensions. This dwarfs the 88 dimensions of the actual player coordinates.*
> 
> *During backpropagation, gradient updates become overwhelmed by high-frequency distance fluctuations between distant, uninvolved players across the pitch. The network effectively drowns the critical local duel around the ball carrier in off-ball spatial noise."*

---

### Slide 9: The Resolution: Structural Regularization via Dropout (Target Time: 13:30 - 15:00 | ~180 words)
> *"If scale dominance is the root cause, then regularizing the relational branch should restore its utility. To test this hypothesis, we introduced stochastic Bernoulli branch dropout directly to the relational latent tensor.*
> 
> *We evaluated dropout rates from $p = 0.1$ to $0.5$. As shown in Figure 3, applying an aggressive dropout rate of $p = 0.4$ fundamentally transforms relational learning:*
> *Test performance surges from $0.1121$ to $0.1497$ $\text{mAP}_{10}$—a $+33.5\%$ relative improvement!*
> *Furthermore, the train-test generalization gap shrinks dramatically.*
> 
> *The mechanism is intuitive: stochastic branch dropout prevents the optimizer from co-adapting to spurious distances between distant players, forcing the network to utilize relational representations as conditional modulations rather than an overparameterized memorization shortcut.*
> 
> *This confirms that relational inductive biases are viable in multi-agent sports, but only when aggressively regularized against dense off-ball noise."*

---

### Slide 10: Action-Specific Divergence (Target Time: 15:00 - 16:30 | ~180 words)
> *"A critical question remains: Is relational structure equally beneficial across all soccer actions?*
> 
> *When we decompose performance by event type, a sharp divergence emerges:*
> *For open-pitch actions, such as `PASS` and `HEADER`, dense relations actively harm performance (a $-0.018$ metric drop). Passing events span 30 to 50 meters of open pitch; fully connected graphs connect dozens of irrelevant players, injecting massive uncorrelated noise.*
> *In contrast, for localized convergence actions, such as `DRIVE` and `TACKLE`, relational modeling provides consistent positive gains under both evaluation scorers.*
> 
> *Tackles and dribble challenges occur within compact, high-density 5-meter clusters where relative displacement vectors directly capture closing speed and containment angles.*
> 
> *The takeaway for architecture design is unequivocal: complete, all-to-all graphs are physically mismatched to pitch-wide sports. Future architectures must employ dynamic radius or ball-centric $k$-NN graphs."*

---

### Slide 11: Prescriptive Guidelines for Sports AI (Target Time: 16:30 - 18:30 | ~200 words)
> *"Based on our empirical and diagnostic findings, we offer three clear guidelines for the multi-agent sports AI community:*
> 
> *1. Prioritize Kinematics Over Video: In broadcast sports where player tracking is available, coordinate trajectories carry $>95\%$ of anticipatory momentum. Spending large compute budgets on heavy 3D video backbones without validating coordinate baselines is inefficient.*
> 
> *2. Prune and Regularize Complete Graphs: Deploying dense $O(N^2)$ graphs across 22 players creates severe scale dominance. Researchers must apply aggressive branch dropout ($p \ge 0.4$) or enforce ball-centric spatial sparsity.*
> 
> *3. Mandate Causal Shuffling for Multimodal Claims: Standard ablation via zeroing can mislead researchers by inducing structural shock. Multimodal claims must be verified through temporal shuffling to confirm that representations are genuinely used as dynamic drivers."*

---

### Slide 12: Conclusion & Q&A (Target Time: 18:30 - 20:00 | ~150 words)
> *"In conclusion, this thesis has provided:*
> *An empirical discovery: showing that broadcast video provides static presence context rather than anticipatory dynamics;*
> *A structural diagnosis: statistically confirming the relational scale-dominance trap ($p = 0.019$);*
> *A methodological solution: recovering relational utility via branch dropout ($0.1121 \to 0.1497$ $\text{mAP}_{10}$);*
> *And an open-source, fully reproducible experimental benchmark pinned to verified dataset checksums.*
> 
> *All code, LaTeX manuscripts, vector figures, and audit logs are archived and fully verifiable.*
> 
> *I want to thank my advisor, the defense committee, and my peers for their invaluable support. I now welcome your questions."*
