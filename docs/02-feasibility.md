# Feasibility

[Roadmap](../README.md) | [Previous: Question and scope](01-question-and-scope.md) | [Next: Data audit and cleaning](03-data-audit.md)

Before building anything for ten matches, we ran the whole chain on one.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/diagrams/feasibility-dark.svg">
  <img alt="Flowchart of the one-match feasibility pilot" src="../assets/diagrams/feasibility.svg">
</picture>

## The pilot

- Match 117093: access, annotation schemas, windows, leakage control, video decoding and features.
- Frame-index alignment failed: 67,625 decoded video frames against 67,650 game-state frames in one half.
- The video's clock starts at 1.000 s. A box overlay drawn by timestamp landed on the players; by index it did not.
- Decision on 20 August: [go, with strict scope control](../archive/vault/14_decisions/2026-08-20%20-%20Feasibility%20Pilot%20GO%20Decision.md).
- Rule from then on: [align by timestamp](../archive/vault/14_decisions/2026-08-20%20-%20Timestamp%20Based%20RGB%20GSR%20Alignment%20Rule.md). Release v1.2 later changed the clock, see [the v1.2 clock decision](../archive/vault/14_decisions/2026-09-24%20-%20D2%20Adopt%20v1.2%20Clock.md).
- The pilot did not show that fusion helps.

## From one match to ten

- [Four notebooks](../archive/vault/14_decisions/2026-09-14%20-%20Four%20Notebook%20Pipeline%20Split.md), so that CPU work never holds a GPU session.
- [Two checks before training](../archive/vault/14_decisions/2026-09-14%20-%20Gate%20H%20and%20Gate%20E%20Pre-Task%20Protocol%20Established.md): what will the data stage cost, and does the video offset hold everywhere.
- Cost: about 5.8 minutes per match with the GPU busy 0.34% of the time, so [that stage runs on CPU](../archive/vault/14_decisions/2026-09-15%20-%20Gate%20H%20Resolved%20CPU%20Only%20Feasible.md).
- Offset: about 1 s in 14 of 20 halves, absent in 6. About 10 s of tail video missing in 10 of 20.
- So the offset is [handled per half](../archive/vault/14_decisions/2026-09-16%20-%20Gate%20E%20Extension%20Run%20Across%20Ten%20Matches.md). A constant would have misaligned data silently.

## Code

- [SoccerTrack_v2_Feasibility_01](../notebooks/1_acquisition_and_audit/SoccerTrack_v2_Feasibility_01.ipynb)
- [multi_match_offset_check](../notebooks/1_acquisition_and_audit/multi_match_offset_check.ipynb)
- [N1_acquire_validate](../notebooks/1_acquisition_and_audit/N1_acquire_validate.ipynb) with [common.py](../code/pipeline_v1_0/common.py)

---

[Roadmap](../README.md) | [Previous: Question and scope](01-question-and-scope.md) | [Next: Data audit and cleaning](03-data-audit.md)
