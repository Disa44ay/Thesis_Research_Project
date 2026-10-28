---
type: artifact-record
status: partial-stale-export
release: "Release 07"
updated: 2026-10-14
evidence: VERIFIED (workbook opened 2026-10-14)
sources:
  - "BAA_B0-B5_Results.xlsx, 546,214 bytes, sha256 dfb37a74f317ef71c8382f1c5f63fa5444d6d686953c2ebb18c20b57b2123b99"
  - "claude/GOVERNANCE_RESOLUTION_2026-10-06.md H-2 to H-4"
  - "drive:claude_sync/CURRENT_STATE.md §8 and CHAT_LEDGER.md L-20, as_of 2026-10-28T07:40:00Z"
related:
  - "[[29_results_and_evidence/RESULTS_INDEX]]"
  - "[[29_results_and_evidence/TRAINING_DYNAMICS]]"
  - "[[32_provenance_and_governance/SOURCE_STORES_MAP]]"
---

# Results workbook `BAA_B0-B5_Results.xlsx`

## Where it is

- claude.ai Project files (uploaded 2026-10-03, re-uploaded 2026-10-05).
- To be copied into Drive `Thesis_Project_v12/` (researcher, 2026-10-14).
- **Not stored in this vault**, by the researcher's rule: the vault holds the
  results and findings, not binary result files.

## Sheets

| Sheet | Content |
|---|---|
| Epoch Data | per-epoch train/val (weighted and raw) for B1–B4, 5 folds, 364 rows |
| Fold Comparison | mAP10 pivot B1–B4, fold-win counts, convergence epochs with tags, decision log |
| Charts & Findings | training-curve images, findings text |
| Final Summary | B0–B5 mean/std mAP10 and mAP9; 3 Wilcoxon rows; RQ1 takeaway |

The Final Summary means match `final_summary.json` exactly
(e.g. B3 0.133432, B5 0.128516).

## Known gaps (do not cite the workbook's own text)

- Only 3 of the 10 pairwise tests; the full table is in
  [[29_results_and_evidence/PAIRWISE_SIGNIFICANCE]].
- No B5 epoch sheet; no B0 or B5 per-fold values; no data-efficiency sheet.
- Fold Comparison and Charts sheets still say "B5 not yet run" / "four
  completed variants" while Final Summary lists B5 complete.
- The RQ1 takeaway says game-state fusion "helps", "the core motivation is
  supported" and that B4 "actively hurt". That is stronger than the evidence;
  use the wording in [[31_defensibility_and_positioning/CLAIM_WORDING_RULES]].
- It says "9 training matches per fold"; folds train on 7 or 8 matches.

## Action still open

Re-export the workbook from the Drive JSONs with all 10 tests, B5 epochs, B0
per-fold values and corrected text (flagged 2026-10-06, not done).

**Confirmed still not done, 2026-10-28** [REPORTED, via the `claude_sync/`
Desktop bridge]: a corrected rebuild (fixing an openpyxl formula-shift bug,
expanding to all 10 Wilcoxon pairs, adding fresh B5 data) was in fact built
and delivered to the researcher via chat on 2026-10-16, but was **never
re-uploaded to either the claude.ai Project file store or any Drive
account** — both still hold the pre-10-16 version as far as either side of
this sync can tell. The separate `RESEARCH_TRACKER.xlsx` in the claude.ai
Project's own file store is reported stale for the same reason (dates to
~2026-10-05, pre-10-16 rebuild). Note: the Google Sheet named
`RESEARCH_TRACKER` on Drive (file id
`1gScjOWISy4dHeokdVZW6031emmtbXqEk8Yv01uBNUr0`) that this vault cross-checked
numbers against earlier in Phase 3 is a **different file** from the stale
Project `.xlsx` of the same name — it was built directly by a 2026-10-19/20
chat with live Drive access and its own CONFIRMED rows were independently
re-verified against raw JSON by this vault, so that cross-check is not
undermined by this staleness report. If exact current numbers are needed
from a workbook, prefer section 4 of `claude_sync/CURRENT_STATE.md` or the
raw per-fold result files this vault already cites directly, not either
`.xlsx`.
