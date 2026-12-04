Experiment Status

Controlled thesis experiments have not yet started because the dataset,
baseline, validated gap, and final research question are not locked.

Planned requirements once topic locks

Baseline reproduction, evaluation script, experiment tracker, proposed
contribution, ablations, robustness checks, error analysis, compute or
runtime tracking, figures, tables, and reproducibility notes.

Do not record predicted improvements as results.

Update 2026-08-12

No model experiments have started. The research has moved from topic
discovery into benchmark and baseline design.

Active experiment planning nodes:

1.  [[08_experiments/BENCHMARK_DESIGN_DRAFT]]
2.  [[08_experiments/BASELINE_AND_ABLATION_PLAN]]

Update 2026-08-20 (Release 05)

Still no model experiments have run. What changed: the feasibility
pilot executed successfully (GO decision, see
[[../22_feasibility/FEASIBILITY_STUDY_REPORT]]), and a real 1,092-window
benchmark now exists for one match, with execution details in
[[EXPERIMENT_LOG]] and the execution-ready comparison design in
[[../23_experiment_framework/EXPERIMENT_PROTOCOL]]. Baseline training
(B0-B5) still has not started; it is gated on the ten-match extension,
canonical revision pinning, and independent teammate replication listed
in [[../13_execution/ROADMAP]].

------------------------------------------------------------------------

Update 2026-10-14 (Release 07)

All six variants (B0–B5) are trained and evaluated on 5 grouped folds over 9
matches (2026-10-02/03), with N4 aggregation, a data-efficiency study and a GSR
alignment check. Results: [[../29_results_and_evidence/RESULTS_INDEX]].
Main-protocol mean mAP10: B0 0.0677, B1 0.1270, B2 0.1350, B3 0.1334, B4
0.1258, B5 0.1285; no pairwise difference is significant at n = 5. Independent
teammate replication is still open.

------------------------------------------------------------------------
