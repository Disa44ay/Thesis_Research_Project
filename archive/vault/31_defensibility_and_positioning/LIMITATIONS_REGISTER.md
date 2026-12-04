---
type: register
status: current
release: "Release 07"
updated: 2026-10-14
evidence: "SECONDARY unless marked"
sources:
  - "claude/LIMITATIONS_2026-10-04.md (revised 2026-10-05, 2026-10-13)"
  - "claude/HANDOUT_DRAFT_TEXT_2026-10-05.md §11"
  - "Drive fold_diagnostic_n4.json (read 2026-10-14) for item 7's caveat"
related:
  - "[[31_defensibility_and_positioning/DEFENSIBILITY_VERDICT]]"
  - "[[31_defensibility_and_positioning/OPEN_ITEMS]]"
  - "[[31_defensibility_and_positioning/CLAIM_WORDING_RULES]]"
---

# Limitations register (for the thesis write-up)

| # | Limitation | Severity | Evidence / note |
|---|---|---|---|
| 1 | **Statistical power.** 5 folds; Wilcoxon minimum p 0.0625; all 10 B1–B5 tests Holm p = 1.0 | governs every claim | [[29_results_and_evidence/PAIRWISE_SIGNIFICANCE]] (VERIFIED) |
| 2 | **GSR zero offset** (`idx = 5j`) supported by a 24-sample heuristic check, not established | highest-leverage open item | [[29_results_and_evidence/GSR_ZERO_OFFSET_PIXEL_CHECK]] |
| 3 | **132877 H1 +12-frame Gate E residual** never explained; the match is in training | disclose | [[25_gate_validation/GATE_E_MULTI_MATCH_OFFSET_RESULTS]] |
| 4 | **132877 released via a post hoc T4b correction** and a researcher judgment (Option B) | disclose | [[30_failures_and_fixes/BUG_HELD_TEST_T4B_RULE]] |
| 5 | **Data curve still rising** (0.1245 → 0.1230 → 0.1266 → 0.1324) | qualifies RQ2 | [[29_results_and_evidence/DATA_EFFICIENCY_STUDY]] |
| 6 | **Single seed**; second B3 run differs by −0.0046 to +0.0091 per fold; identical settings unconfirmed | qualifies all gaps | same |
| 7 | **Sparsity test weak**: pair-valid density varies only 0.3868–0.3878 across folds (noted in this release) | qualifies RQ2 mechanism | [[29_results_and_evidence/PER_CLASS_AND_FOLD_DIAGNOSTICS]] (VERIFIED) |
| 8 | **Scorer dependence**: the two scorers order B1/B3/B4/B5 differently; PASS flips sign for B4 | name the scorer | [[29_results_and_evidence/OFFICIAL_PROTOCOL_RESULTS]] (VERIFIED) |
| 9 | **HEADER n = 27** (3–7 per test fold) | report mAP9 too | [[27_data_pipeline_execution/DATASET_COUNTS_LEDGER]] |
| 10 | **Small fixed capacity** (1.35–1.59M params); findings scoped to this regime | scope claims | [[14_decisions/2026-10-01 - Keep Model Capacity Small]] |
| 11 | **Visual backbone never ablated** (5 FPS, ResNet-18, 512-d, FP16) | may move B1 | [[14_decisions/2026-09-22 - N2 Visual Feature Spec Locked]] |
| 12 | **No independent replication** of N1 or anything downstream | standard ask | [[22_feasibility/FEASIBILITY_REPLICATION_STATUS]] |
| 13 | **Not comparable with FAANTRA's published numbers** (panoramic vs broadcast, other matches, FAANTRA training size Unknown) | state next to the table | [[14_decisions/2026-10-01 - Official Scorer As Labelled Reference Only]] |
| 14 | **8-match diagnostics** (Parts J–N, off-pitch %) not recomputed for 9 matches | cite as 8-match | [[27_data_pipeline_execution/OFF_PITCH_ROSTER_SPEED_CHECKS]] |
| 15 | **132877 has no v1.0 reference features** to cross-check | permanent | [[27_data_pipeline_execution/MATCH_132877_N2_EXTRACTION]] |

## Closed items (do not list as limitations)

- **Dataset revision pinned** — commit `325bd4c5…`, lock_sha256
  `12384556…0767ab` ([[27_data_pipeline_execution/V12_RELEASE_LOCK]]). The Hub
  tag `v1.2` points to another commit with identical content.
- Feature-row indexing (5j) — closed 2026-09-30.
