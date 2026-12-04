# Positions Over Pixels? What a Fused Model Uses to Anticipate Football Actions

A B.Sc. thesis on ball action anticipation. From 30 seconds of match history, a model predicts every on-ball action of 10 classes in the next 5 seconds. This page is the roadmap: what we tried, what broke, what we decided, and what the evidence supports.

Read this page top to bottom for the short version. Each section links to a longer page in [docs/](docs/), and every decision links to the note that records it.

## Short answers

| Question | Answer | Evidence |
|---|---|---|
| Which data problems must be fixed first? | Video timing varies by half, tail video is missing in half of the halves, one match has a calibration defect, and the ball track leaks the next event. | Audit of 20 halves |
| What does the fused model use from each input? | Video as general context. The information about the current moment comes from player positions. | Remove, replace and player-removal probes |
| Do player-to-player relations help? | It depends on the encoder. A flat pair-feature encoder is significantly worse than no relations; dropout brings it back to their level. Learned attention is not different from no relations. | 9-match test, p < 0.02; dropout p = 0.028 |

Source: [report table `tab:res_summary`](archive/vault/10_writing/overleaf_report/chapters/04_results.tex).

These findings hold for one dataset of 9 matches, at about 1.5M parameters, with one training seed.

## The journey

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/diagrams/journey-dark.svg">
  <img alt="Timeline of the thesis from 10 August to 16 November 2026" src="assets/diagrams/journey.svg">
</picture>

## Contents

1. [Question and data](#1-question-and-data)
2. [Feasibility](#2-feasibility)
3. [Data audit and cleaning](#3-data-audit-and-cleaning)
4. [Inputs and folds](#4-inputs-and-folds)
5. [Six models and the first run](#5-six-models-and-the-first-run)
6. [The missing normalization](#6-the-missing-normalization)
7. [What the models use](#7-what-the-models-use)
8. [What we claim and what we do not](#8-what-we-claim-and-what-we-do-not)
9. [Compute and open work](#9-compute-and-open-work)
10. [Code and failures](#10-code-and-failures)

## 1. Question and data

- Data: SoccerTrack v2, release v1.2. Fixed-camera 4K panoramic video, plus player positions, teams and timestamped ball events.
- Used: 9 of 10 matches, 9,928 windows.
- Classes: 10 ball actions. PASS and DRIVE make up most targets. HEADER appears 27 times.

How the scope narrowed:

| Decision | Reason |
|---|---|
| [Stay inside football](archive/vault/14_decisions/2026-08-10%20-%20Football%20Scope%20Locked.md) | Depth in one domain beat another broad survey under the title deadline. |
| [Narrow to relation-aware anticipation](archive/vault/14_decisions/2026-08-12%20-%20Candidate%2001%20Narrowed%20to%20Relation%20Aware%20Multimodal%20BAA.md) | The broader game-state ideas already existed in the literature we found. |
| [No end-to-end training on raw 4K](archive/vault/14_decisions/2026-08-12%20-%20Raw%204K%20End%20to%20End%20Training%20Rejected.md) | Too expensive. Extract frozen features once, train on them many times. |

More: [question and scope](docs/01-question-and-scope.md).

[Back to contents](#contents)

## 2. Feasibility

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/diagrams/feasibility-dark.svg">
  <img alt="Flowchart of the one-match feasibility pilot" src="assets/diagrams/feasibility.svg">
</picture>

- We tested the whole chain on one match, 117093: access, schemas, windows, leakage, video decoding and features.
- The first alignment attempt failed. The video had 67,625 frames, the game state 67,650, and the video clock started at 1.000 s.
- Matching by frame index was wrong, so we [aligned by timestamp](archive/vault/14_decisions/2026-08-20%20-%20Timestamp%20Based%20RGB%20GSR%20Alignment%20Rule.md).
- Result: [go, with strict scope control](archive/vault/14_decisions/2026-08-20%20-%20Feasibility%20Pilot%20GO%20Decision.md). The pilot did not show that fusion helps.

Later we measured the data stage and found the GPU almost idle, so [validation moved to CPU](archive/vault/14_decisions/2026-09-15%20-%20Gate%20H%20Resolved%20CPU%20Only%20Feasible.md).

More: [feasibility](docs/02-feasibility.md).

[Back to contents](#contents)

## 3. Data audit and cleaning

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/diagrams/audit-dark.svg">
  <img alt="Flowchart of matches and windows removed by the audit" src="assets/diagrams/audit.svg">
</picture>

Release v1.2 changed what a frame index means. We [started a separate track](archive/vault/14_decisions/2026-09-24%20-%20D1%20Separate%20v1.2%20Track.md) and [adopted the new clock](archive/vault/14_decisions/2026-09-24%20-%20D2%20Adopt%20v1.2%20Clock.md). All trained results come from that track.

| Problem | Found | Handling |
|---|---|---|
| Video start offset | About 1 s in 14 of 20 halves, absent in 6 | Aligned per half |
| Missing tail video | About 10 s in 10 of 20 halves | Windows follow the decoded video clock |
| Calibration defect | Two swapped keypoints in match 132831 | Match excluded |
| Ball track | Interpolated between events, so it points at the next one | [Never a model input](archive/vault/14_decisions/2026-09-24%20-%20D4%20Ball%20Track%20Excluded%20From%20Inputs.md) |
| Bad player cells | Far off the pitch, or a surplus player outside it | Masked by rule |

Source: [report table `tab:audit`](archive/vault/10_writing/overleaf_report/chapters/03_methodology.tex).

One decision we reversed: match 132877 was [quarantined](archive/vault/14_decisions/2026-09-22%20-%20Match%20132877%20Quarantined%20In%20N1.md) on the old release, then [released](archive/vault/14_decisions/2026-09-29%20-%20Held%20Matches%20Option%20B.md) on v1.2. That was a judgment on evidence after a test was corrected, and one 12-frame residual is still unexplained.

The cleaning code, [`preprocess_v12.py` lines 60 to 65](code/pipeline/preprocess_v12.py#L60-L65):

```python
bx, by = np.abs(pos[..., 0]) - PITCH_HALF_X, np.abs(pos[..., 1]) - PITCH_HALF_Y
outside = mask & ((bx > GRID_X) | (by > GRID_Y))
far = mask & (np.maximum(bx, by) > FAR_M)
tp = team_present(mask, team_code)
per_slot_team = tp[:, np.asarray(team_code).astype(int)]
extra = outside & (per_slot_team > TEAM_MAX)
```

- A cell is removed if it is more than 5 m past a line, or if it is outside the pitch (by more than one grid cell) while its team shows more than 11 players.
- A frame is flagged if a team is left with 8 or fewer players, or fewer than 20 remain in total.
- Windows with a flagged frame in the 30 s they observe are dropped: 9,972 became 9,928.
- A third guard removes cells faster than 12 m/s. It flags nothing in the current data.
- Frames are never deleted, so the video index still matches.

Source: [preprocessing run](archive/vault/27_data_pipeline_execution/D9_PREPROCESSING_RUN.md). The thesis report words these rules differently. This page [follows the code](archive/vault/14_decisions/2026-12-05%20-%20Cleaning%20Rules%20Described%20As%20The%20Code%20Ran.md).

Alignment limit: a box-sharpness check on two halves peaks at zero shift, but two night halves still look misaligned.

More: [data audit and cleaning](docs/03-data-audit.md).

[Back to contents](#contents)

## 4. Inputs and folds

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/diagrams/pipeline-dark.svg">
  <img alt="Data flow from video, game state and ball actions to training windows" src="assets/diagrams/pipeline.svg">
</picture>

- Every window has 150 steps: 30 s at 5 Hz.
- Video: a frozen ResNet-18 vector of 512 values per step.
- Game state: position and velocity for up to 35 player slots.
- Pair features (B4 only): distance, same team, relative speed for 595 pairs.
- Main protocol: [5 folds grouped by match](archive/vault/14_decisions/2026-09-30%20-%20Five%20Fold%20Grouped%20Cross%20Validation.md), so no match is in both training and test.

With 5 folds, the paired Wilcoxon test cannot go below p = 0.0625. For the relation questions we added nine leave-one-match-out folds.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/diagrams/protocols-dark.svg">
  <img alt="The five-fold protocol and the nine-match protocol" src="assets/diagrams/protocols.svg">
</picture>

More: [inputs and folds](docs/04-inputs-and-folds.md).

[Back to contents](#contents)

## 5. Six models and the first run

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/diagrams/model-ladder-dark.svg">
  <img alt="Shared architecture of models B1 to B5" src="assets/diagrams/model-ladder.svg">
</picture>

| Model | Inputs | mAP10 | mAP9 |
|---|---|---|---|
| B0 | none (statistical floor) | 0.0677 ± 0.0041 | 0.0752 ± 0.0045 |
| B1 | video | 0.1270 ± 0.0102 | 0.1395 ± 0.0110 |
| B2 | game state | 0.1350 ± 0.0129 | 0.1429 ± 0.0067 |
| B3 | video and game state | 0.1334 ± 0.0059 | 0.1439 ± 0.0062 |
| B4 | B3 and flat pair features | 0.1258 ± 0.0107 | 0.1364 ± 0.0110 |
| B5 | B3 and player attention | 0.1285 ± 0.0060 | 0.1402 ± 0.0065 |

Source: [report table `tab:res_main`](archive/vault/10_writing/overleaf_report/chapters/04_results.tex).

Main protocol, mean and standard deviation over 5 folds.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/diagrams/results-dark.svg">
  <img alt="Bar chart of mAP10 and mAP9 for B0 to B5" src="assets/diagrams/results.svg">
</picture>

- Every learned model scores about twice the floor.
- B2 is ahead of B1 on 4 of 5 folds. No pair is significant after correction.
- On mAP9, which drops HEADER, B3 is narrowly ahead of B2. Their order depends on one rare class.
- The official SoccerNet scorer also puts B2 first.

More: [six models and the first run](docs/05-models-and-first-run.md).

[Back to contents](#contents)

## 6. The missing normalization

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/diagrams/normalization-dark.svg">
  <img alt="Flowchart from the first run to the second run" src="assets/diagrams/normalization.svg">
</picture>

- The first run fed raw positions, velocities and pair values into the network.
- We [added z-score normalization](archive/vault/14_decisions/2026-10-23%20-%20Apply%20Z-Score%20Normalization%20To%20State%20And%20Relation%20Inputs.md) and retrained B2 to B5. B1 has no game-state input.
- The same pass swapped in re-extracted video features, so the effect of each change alone was not measured.
- The 72% share comes from an earlier diagnostic and was not re-derived.

| Model | First run | Second run |
|---|---|---|
| B2 | 0.1350 | 0.1452 |
| B3 | 0.1334 | 0.1320 |
| B4 | 0.1258 | 0.1204 |
| B5 | 0.1285 | 0.1268 |

Source: [report table `tab:res_retrain`](archive/vault/10_writing/overleaf_report/chapters/04_results.tex).

The order stayed B2, B3, B5, B4. We [claim nothing about why](archive/vault/14_decisions/2026-11-01%20-%20No%20Defensible%20Claim%20On%20B4-B5%20Relations%20Regression%20Yet.md) B4 and B5 did not improve.

More: [the missing normalization](docs/06-normalization-and-second-run.md).

[Back to contents](#contents)

## 7. What the models use

Fused model B3, change in mAP10 at test time:

| Input | Removed | Replaced with a nearby window's |
|---|---|---|
| Video | -15.6% | -0.8% |
| Game state | -7.5% | -14.3% |

Source: [report table `tab:res_probes`](archive/vault/10_writing/overleaf_report/chapters/04_results.tex).

- The model needs video to be there, but barely notices when it comes from another moment.
- A wrong game state hurts almost as much as having no video.
- Removing players step by step lowers B2 and B3 once more than half are gone. The video-only control stays flat.
- These probes ran on the first-run models.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/diagrams/removal-dark.svg">
  <img alt="Line chart of mAP10 as players are removed from the game state" src="assets/diagrams/removal.svg">
</picture>

Relations, nine leave-one-match-out folds, normalized inputs:

| Model | Mean mAP10 |
|---|---|
| B3, no relations | 0.1347 |
| B4, flat | 0.1229 |
| B4 with dropout 0.4 | 0.1374 |
| B5, attention | 0.1409 |

Source: [report tables `tab:res_lomo` and `tab:res_lomo_tests`](archive/vault/10_writing/overleaf_report/chapters/04_results.tex).

- B4 is significantly worse than B3 and B5. B5 and B3 do not differ significantly.
- Dropout improves B4 on 8 of 9 matches (t test p = 0.028, exact Wilcoxon p = 0.055).
- The dropout rate was chosen on a fold that shares two of those matches.
- Under both scorers, DRIVE and PLAYER SUCCESSFUL TACKLE gain from relations.

More: [what the models use](docs/07-what-the-models-use.md).

[Back to contents](#contents)

## 8. What we claim and what we do not

The first two research questions asked whether state helps over video and whether relations help over flat state. We [replaced them with three diagnostic questions](archive/vault/14_decisions/2026-11-08%20-%20Research%20Questions%20Reframed%20To%20Three%20Diagnostic%20RQs.md): data pitfalls, input use and relation encoding.

| We say | We do not say |
|---|---|
| Game state is ahead of video on 4 of 5 folds, not significant | Game state outperforms video |
| The fused model uses video as general context | Video is useless |
| The flat encoder is significantly worse in the 9-match test | Relations hurt |
| The cause of that weakness is not isolated | Input scale caused it |

Source: [claim wording rules](archive/vault/31_defensibility_and_positioning/CLAIM_WORDING_RULES.md).

Limits: 9 matches from one dataset; tracking data never audited for accuracy; one frozen backbone; one seed per fold (a repeat of B3 moved by up to 0.009 on a fold).

More: [claims, limits and open work](docs/08-claims-and-open-work.md).

[Back to contents](#contents)

## 9. Compute and open work

About 40 hours of A100 GPU, 80 hours of T4 GPU and 220 hours of CPU, for about 63 training and evaluation runs plus data checks and feature extraction.

| Open item | Where it stopped |
|---|---|
| Training on the 10 fps video features | Extracted for all 18 halves, never used |
| Probes on the normalized models | Run on first-run models only |
| Equal inputs for B4 and B5 | B4 gets team membership, B5 does not |
| Several seeds | One training per model per fold |
| More data | Score still rising at 100% of training matches |

Source: [report table `tab:future_work`](archive/vault/10_writing/overleaf_report/chapters/05_conclusion.tex).

[Back to contents](#contents)

## 10. Code and failures

| Folder | What is in it |
|---|---|
| [code/](code/README.md) | The shared pipeline modules, with evidence of which versions ran |
| [notebooks/](notebooks/README.md) | 30 of the 31 notebooks in the report, outputs removed |
| [docs/](docs/) | One page per phase |
| [assets/diagrams/](assets/diagrams/) | Diagrams as SVG, with their HTML sources |
| [report/](report/README.md) | Where the thesis report sources are |
| [archive/vault/](archive/vault/README.md) | The full research vault as it was before this layout |

The code segments that decided something are quoted in the [code map](docs/09-code-map.md):

| Segment | What it settled |
|---|---|
| [Verified file fetch](docs/09-code-map.md#1-a-file-is-used-only-if-it-matches-the-lock) | One pinned dataset release |
| [Cell masking](docs/09-code-map.md#2-which-player-cells-are-masked) | What cleaning removes |
| [Time target](docs/09-code-map.md#3-finding-the-time-target) | Which field the model learns |
| [NaN cleanup and z-score](docs/09-code-map.md#4-nan-cleanup-and-normalization) | The second training run |
| [Uncertainty loss](docs/09-code-map.md#5-a-loss-that-cannot-be-used-for-stopping) | The stopping rule |
| [Remove and replace](docs/09-code-map.md#6-the-remove-and-replace-probe) | What each input contributes |
| [Branch dropout](docs/09-code-map.md#7-dropping-the-relation-branch) | The flat encoder follow-up |

Some of the 19 recorded bugs:

| Bug | What happened |
|---|---|
| [No normalization](archive/vault/30_failures_and_fixes/BUG_NO_NORMALIZATION_STATE_RELATION_SCALE.md) | State and relation inputs had no normalization at all |
| [NaN in empty slots](archive/vault/30_failures_and_fixes/BUG_NAN_LEAK_STATE_INPUTS.md) | Absent players crashed B2 and B3 |
| [Unbounded loss](archive/vault/30_failures_and_fixes/BUG_UNCERTAINTY_LOSS_UNBOUNDED.md) | The uncertainty-weighted loss has no lower bound |
| [Wrong time target](archive/vault/30_failures_and_fixes/BUG_TIME_TARGET_FIELD.md) | `position_ms` was used instead of `normalized_time` |
| [Truncated AP sweep](archive/vault/30_failures_and_fixes/BUG_AP_SCORE_THRESHOLD.md) | The sweep stopped at actionness 0.5 |
| [Fold pairing](archive/vault/30_failures_and_fixes/BUG_FOLD_PAIRING_BY_POSITION.md) | Paired tests matched folds by list position |

[All failures](archive/vault/30_failures_and_fixes/FAILURES_INDEX.md) · [All decisions](docs/decisions.md) · [Thesis report sources](archive/vault/10_writing/overleaf_report) · [Full research vault](archive/vault/README.md)

[Back to contents](#contents)
