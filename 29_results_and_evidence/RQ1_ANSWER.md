---
type: research-answer
status: answer-for-thesis
release: "Release 07"
updated: 2026-10-14
evidence: "numbers VERIFIED; interpretation is the project's reading"
sources:
  - "final_summary.json, all_pairwise_significance_n4.json, official_faantra_protocol_scores.json (Drive, read 2026-10-14)"
  - "claude/LIMITATIONS_2026-10-04.md item 1"
related:
  - "[[29_results_and_evidence/B0_B5_MAIN_PROTOCOL_RESULTS]]"
  - "[[29_results_and_evidence/PAIRWISE_SIGNIFICANCE]]"
  - "[[29_results_and_evidence/DATA_EFFICIENCY_STUDY]]"
  - "[[06_research_gaps/Gap - Multimodal Game State Fusion for BAA]]"
  - "[[31_defensibility_and_positioning/CLAIM_WORDING_RULES]]"
---

# RQ1 — does explicit player game state improve short-horizon BAA over visual-only?

> RQ1: "Does explicit player-level game-state information improve short-horizon
> Ball Action Anticipation compared with a visual-only model?"

## Answer

**A consistent directional improvement, not statistically confirmed at n = 5.**

| Comparison | Main protocol mAP10 | Folds | p (raw / Holm) |
|---|---|---|---|
| B2 state vs B1 visual | 0.1350 vs 0.1270 (+0.0080) | B2 ahead 4/5 | 0.1875 / 1.0 |
| B3 fusion vs B1 visual | 0.1334 vs 0.1270 (+0.0064) | B3 ahead 4/5 | 0.125 / 1.0 |
| B3 fusion vs B2 state | −0.0016 | B3 ahead 3/5 | 0.8125 / 1.0 |

The same direction holds under the official scorer (fold-mean B1 0.1323,
B2 0.1457, B3 0.1435).

## What can be said

1. Game state carries anticipation signal: state-only (B2) reaches at least
   the visual-only level and is ahead on 4 of 5 folds.
2. Adding frozen ResNet-18 video on top of game state (B3 vs B2) adds nothing
   measurable here (mean gap −0.0016, 3 of 5 folds).
3. All informed variants roughly double the statistical floor (B0 0.0677), so
   the task is learnable at this data size.

## What cannot be said

- That game state "significantly" or "clearly" outperforms video.
- That state is sufficient in general, or that video is useless.
- Anything at another backbone, frame rate or model size.

## Proposed explanation (not tested)

GSR hands the state branch an already-structured description of the pitch,
while the visual branch must learn that structure from pixels through a frozen,
never-ablated backbone and a small model. With 9,928 windows, clean
structured input may simply be easier to exploit.

## Why the evidence is thin

5 folds (minimum possible p 0.0625); single seed; the data curve had not
flattened ([[29_results_and_evidence/DATA_EFFICIENCY_STUDY]]); a second B3
training differed by up to 0.009 per fold, as large as the gaps between
models. See [[31_defensibility_and_positioning/LIMITATIONS_REGISTER]].

## Update 2026-10-28 (Phase 3 vault reconciliation)

A match-level significance test (n = 9 matches, stronger than the n = 5 fold
test above) and a causal state-perturbation probe were discovered during a
Drive inventory pass and added to the vault:

- [[29_results_and_evidence/MATCH_LEVEL_SIGNIFICANCE_N9]]: still no pair
  significant after Holm correction at n = 9, but the 95% bootstrap CI
  **excludes zero for B1 vs B2 and B1 vs B3** — suggestive (not confirmatory)
  support for state-only and fusion beating visual-only, same direction as
  the main answer above.
- [[29_results_and_evidence/CAUSAL_ABLATION_PROBES]]: corrupting game state at
  increasing doses degrades B2/B3 in a graded, knee-shaped way, while B1's
  state-free control line is exactly flat — direct causal evidence that B2/B3
  actually use state content, not an artifact of its mere presence. Shuffling
  (not just zeroing) state is nearly as costly as removing it, meaning wrong
  state actively misleads the model rather than being merely uninformative.

Neither new result changes the verdict ("consistent directional improvement,
not statistically confirmed"); both make the existing direction harder to
dismiss as noise.

## Prior work context

State helping action *recognition* is not new (e.g. SoccerNet-GAR, per the
2026-10-06 literature note). The contribution is the controlled comparison for
*anticipation* on SoccerTrack v2.
[[31_defensibility_and_positioning/LITERATURE_GAP_2026-10]].

## Decisions that cite this note

- [[14_decisions/2026-10-01 - Build Order Follows RQ Dependency]]
- [[14_decisions/2026-11-08 - Final Title And Research Questions]]
