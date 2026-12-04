---
type: reference
status: active
release: "Release 07"
updated: 2026-10-14
evidence: SECONDARY
sources:
  - "Project memory areas/n2_notebook.md (account split), areas/v12_track.md (accounts)"
  - "Project memory overview.md (Colab plan)"
related:
  - "[[32_provenance_and_governance/SOURCE_STORES_MAP]]"
  - "[[20_system_architecture/COMPUTE_BUDGET_AND_STOP_RULES]]"
  - "[[01_goals_constraints/constraints/Research Compute Budget]]"
---

# Compute and accounts

| Stage | Account / runtime | Drive root |
|---|---|---|
| N1, N2 (v1.0 track) | account A, Colab CPU then A100-40GB | `Thesis_Project` |
| v1.2 track: N1, checks, follow-ups, held test, N1c-v2, pre-flight, N3_Prep | the researcher's own student account (owns `Thesis_Project_v12` permanently), CPU | `Thesis_Project_v12` |
| N2 for 132877 | a GPU Colab runtime (account per session) | `Thesis_Project_v12` |
| N3 timing pilot, N3_Train B0–B5, N4 | borrowed Colab Pro account (not the researcher's own), GPU; the `n3_train/` folder is owned by it and shared into `Thesis_Project_v12` | `Thesis_Project_v12/artifacts/n3_train/` |
| Data-efficiency study | T4-class GPU sufficient | same |
| GSR pixel check | CPU | `artifacts/gsr_offset_check/` |

Budget: training was planned on a 100-credit Colab Pro plan; the researcher
does not train B0–B5 on a local CPU. Measured A100 rate ~16 CU/hour; idle
connection ~5 CU/hour ([[28_model_training/N3_TIMING_PILOT]]).

Working pattern: Colab code is delivered at most 3 cells at a time (1 if
heavy), each with a one-line description and a GPU/CPU note; CPU work is
checkpointed to Drive first so GPU sessions only load and run GPU cells.

Deployment constraint unchanged: no recurring paid infrastructure
([[01_goals_constraints/constraints/Zero Cost Deployment]]).

## Update 2026-11-02 — researcher-stated total runtime

Researcher-stated, not independently logged or re-derived (REPORTED):
training used 2 Colab Pro subscriptions, 200 compute-units combined, for an
approximate total of 40 hours of A100 GPU time; CPU-side work (N1/N2
preprocessing, diagnostics) totals over 250 hours. Across the main B0–B5
run (30 fold-runs), the B2–B5 retrain (20 fold-runs), and the ongoing
diagnostic grid (13+ runs so far), roughly 63 training/evaluation runs
have been executed in total. Supersedes this session's own derived
~35–45 hour GPU-time estimate in
[[THESIS_INSTRUCTOR_SUMMARY_2026-11-01.docx]], which was a lower bound computed
from a single timed fold, not a measured total.

## Update 2026-11-09 — researcher-stated totals (supersede the 2026-11-02 CPU figure)

Researcher-stated, not logged (REPORTED): about 40 hours of A100 GPU time (two Colab Pro subscriptions), about 80 hours of T4 GPU time, and about 220 hours of CPU time. The 2026-11-02 note said "over 250 hours" of CPU; the researcher's 2026-11-09 figure of about 220 hours is used in the thesis (Chapter 5, Appendix A.5).
