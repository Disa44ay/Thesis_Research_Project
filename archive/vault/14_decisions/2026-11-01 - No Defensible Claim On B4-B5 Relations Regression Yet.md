---
type: decision
status: decided
date: "2026-10-31/2026-11-01"
release: "Release 09 (post B2–B5 retrain)"
decided_by: "researcher (direct correction)"
evidence: VERIFIED
sources:
  - "claude_sync/B2B5_COLAB_RETRAIN_RESULTS_2026-11-01.md (Drive, file id 19TmDZ9pHvhjcUkwnevPUJiHf48rJSrGAXFpxAAmaTo4), read in full 2026-11-01 — quotes the researcher directly"
related:
  - "[[29_results_and_evidence/B2_B5_RETRAIN_2026-11-01]]"
  - "[[29_results_and_evidence/RQ2_ANSWER]]"
  - "[[31_defensibility_and_positioning/CLAIM_WORDING_RULES]]"
---

# Decision: no claim about B4/B5's post-fix regression is defensible yet, in either direction

## Decision

Neither "relation-aware modelling doesn't help" nor "removing
scale-dominance exposed a real weakness in relations" may be stated as an
established finding anywhere in this vault or the thesis write-up, until
an isolated mechanism test (not just a correlation) exists.

## Reasoning

After the normalization fix (see
[[14_decisions/2026-10-23 - Apply Z-Score Normalization To State And Relation Inputs]]),
B4 and B5 did not improve over B3 — a real, observed correlation. An
earlier draft proposed treating this as a nuanced-but-citable negative
finding. **The researcher rejected this directly: "we dont know why it
happened so its not defensible."** At the time of this decision, none of
the following had been isolated: whether this is scale-dominance-removal
genuinely exposing weak relation information content; an
encoder-architecture confound (B4's flat relation encoder vs. B5's graph
encoder were never compared under identical normalization before this);
a per-branch learning-rate/weight-decay imbalance; or a sample-size
artifact (n = 5 folds cannot clear p < 0.0625 two-sided on a paired
Wilcoxon test even under a fully consistent effect — a structural
ceiling, not evidence of nothing happening, and no such test has actually
been run on this specific B3-vs-B4/B5 difference).

## Alternatives considered

Stating the regression as a defensible negative finding ("relations
don't help at this scale") — rejected by the researcher directly, for the
reason above.

## Consequences

- `N3_B4_Diagnostics_T4.ipynb` was built specifically to close this gap
  (branch-dropout ablation, encoder comparison under matched
  normalization, per-branch LR/weight-decay tests, expanded
  leave-one-match-out validation). Status tracked in
  [[29_results_and_evidence/B2_B5_RETRAIN_2026-11-01]].
- Any existing wording in this vault (including this session's own
  earlier plain-language summaries) that reads as a closed finding on
  this point is superseded by this decision and should be corrected, not
  cited, until the diagnostic notebook reports.

## Update 2026-11-03 — partially resolved for B4 specifically

`N3_B4_Diagnostics_T4.ipynb`'s Experiment 4 (9 leave-one-match-out folds,
matched normalization) found B3-vs-B4 and B4-vs-B5 both statistically
significant (independently re-verified by this session from all 27 raw
result files; see [[29_results_and_evidence/RQ2_ANSWER]]'s 2026-11-03
update). **This decision's restriction is lifted specifically for the claim
"B4's flat-relation encoder is a real, significant regression versus both
no-relations and the graph encoder"** — that claim is now defensible.
Everything else in this decision stands: *why* B4 regresses is still not
isolated to one mechanism, this result is from a separate experiment than
the main A100 retrain, and B5-vs-B3 (whether relation-aware modelling adds
real value over no relations at all) remains exactly as undecided as
before.
