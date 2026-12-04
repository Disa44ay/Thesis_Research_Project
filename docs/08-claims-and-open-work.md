# Claims, limits and open work

[Roadmap](../README.md) | [Previous: What the models use](07-what-the-models-use.md) | [Next: Code map](09-code-map.md)

## The questions changed

The first two questions asked whether state helps over video and whether relations help over flat state. They were [replaced with three diagnostic questions](../archive/vault/14_decisions/2026-11-08%20-%20Research%20Questions%20Reframed%20To%20Three%20Diagnostic%20RQs.md), with [final wording](../archive/vault/14_decisions/2026-11-08%20-%20Final%20Title%20And%20Research%20Questions.md):

1. Which data problems in SoccerTrack v2 must be fixed before video and game state can be used together?
2. What does a model that combines them actually use from each input?
3. Does adding player-to-player relations help, and does the answer depend on how they are encoded?

## Wording rules

| We say | We do not say |
|---|---|
| Game state is ahead of video on 4 of 5 folds, not significant | Game state outperforms video |
| The fused model uses video as general context | Video is useless |
| The flat encoder is significantly worse in the 9-match test | Relations hurt |
| The cause of that weakness is not isolated | Input scale caused it |

Source: [claim wording rules](../archive/vault/31_defensibility_and_positioning/CLAIM_WORDING_RULES.md).

## Limits

- 9 matches from one dataset.
- Tracking data never audited for accuracy.
- One frozen video backbone.
- One model size, about 1.5M parameters.
- One seed per fold. A repeat of B3 moved by up to 0.009 on a single fold.

## Open work

| Item | Where it stopped |
|---|---|
| Training on the 10 fps video features | Extracted for all 18 halves, never used |
| Probes on the normalized models | Run on first-run models only |
| New input for the attention model | B5 sees the same positions and velocities as the state branch |
| Cause of the flat encoder's weakness | Screened on one fold only |
| Equal inputs for B4 and B5 | B4 gets team membership, B5 does not |
| Several seeds | One training per model per fold |
| Backbone and frame-rate choice | Needs AP pooled over all folds |
| Safe use of the ball | A leak-free version was not tested |
| Game-state accuracy | Visual checks only |

Source: [report table `tab:future_work`](../archive/vault/10_writing/overleaf_report/chapters/05_conclusion.tex).

## Compute

About 40 hours of A100 GPU, 80 hours of T4 GPU and 220 hours of CPU.

Source: [report table `tab:app_code`](../archive/vault/10_writing/overleaf_report/back_matter/02_appendix.tex).

## Closing the report

- [Results structure and claim wording](../archive/vault/14_decisions/2026-11-09%20-%20Results%20Chapter%20Structure%20And%20Claim%20Wording.md)
- [Final audit and reference check](../archive/vault/14_decisions/2026-11-16%20-%20Final%20Report%20Audit%20Lit%20Review%20Figures%20Removed%20And%20References%20Verified.md)
- After the audit, the public drafts were brought in line with the report: [dropout claim](../archive/vault/14_decisions/2026-12-04%20-%20Dropout%20Claim%20Corrected%20In%20Drafts%20And%20v0.11.2.md), [retired wording](../archive/vault/14_decisions/2026-12-05%20-%20Retired%20Wording%20Removed%20From%20Drafts%20And%20v0.11.3.md), [title and claims](../archive/vault/14_decisions/2026-12-05%20-%20Current%20Title%20And%20Unsupported%20Claims%20Fixed%20In%20Drafts%20And%20v0.11.4.md).

---

[Roadmap](../README.md) | [Previous: What the models use](07-what-the-models-use.md) | [Next: Code map](09-code-map.md)
