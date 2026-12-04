Public Release Mapping

The repositories preserve the original historical v1-v5 snapshots, but
the Git-facing public history is grouped into synchronized semantic
releases.

  -----------------------------------------------------------------------
  Public release          Historical basis        Milestone
  ----------------------- ----------------------- -----------------------
  Release 01              v1-v2 period            Foundation and Scope
                                                  Formation

  Release 02              v3                      Evidence-Driven
                                                  Candidate Validation

  Release 03              v4                      Scientific Lock and
                                                  Re-verification

  Release 04              v5 plus verified        Execution-Ready
                          post-v5 work through    Proposal and
                          2026-08-16              Feasibility

  Release 05              Release 04 plus the     Feasibility Executed
                          executed feasibility    and Experiment-Ready
                          pilot, 2026-08-16 to
                          2026-08-20

  Release 06              Release 05 plus the     Pre-Implementation
                          Gate H / Gate E         Gate Extension
                          extension pre-tasks
                          and four-notebook
                          pipeline architecture
                          decision, 2026-09-14
                          to 2026-09-17
  -----------------------------------------------------------------------

The public grouping does not erase the original version history.
Historical v1-v5 remain provenance checkpoints, while the public
releases are milestone labels for GitHub and synchronized project
communication.

See [[VERSION_BRIEF]] for the state represented by this snapshot.

## Release 06 scope note

Release 06 stops before N1's execution, per explicit project
instruction. N1 has run per project memory (completed 2026-09-22), but
its results, along with all of N2-N5, are reserved for a future,
separate release. Release 06 covers `25_gate_validation/` (Gate H and
Gate E extension results) and `26_implementation_architecture/` (the
four-notebook pipeline decision, `common.py`'s architecture, and the
general quarantine-mechanism design).

## Release 07 row (added 2026-10-14)

| Public release | Historical basis | Milestone |
|---|---|---|
| Release 07 | Release 06 plus N1–N4 as executed, the v1.2 dataset track, B0–B5 training and evaluation, defensibility and literature work, 2026-09-22 to 2026-10-14 | Implementation and B0–B5 Results |

Release 06 reserved "N1–N5" for a separate release; this is that release. N5
was never scoped on its own; its intended parts ran as N4 and standalone
notebooks. See [[VERSION_BRIEF]] and [[START_HERE]].

## Releases after Release 07 (added 2026-12-04)

| Public release | Version | Historical basis | Milestone |
|---|---|---|---|
| Release 07 corrections | v0.7.1 | 2026-10-14 package plus the 2026-10-27/28 vault reconciliation | Release 07 Corrections |
| Release 08 | v0.8.0 | 2026-10-28 to 2026-11-01 | Post-Release Verification |
| Release 09 | v0.9.0 | 2026-11-01 | B2-B5 Retrain on Normalized Inputs |
| Release 10 | v0.10.0 | 2026-11-01 to 2026-11-02 | Full-History Audit and Instructor Deliverables |
| Release 11 | v0.11.0 | 2026-11-03 to 2026-11-16 | Diagnostic Reframing, Thesis Report and Defense |
| Release 11 corrections | v0.11.1 | 2026-12-04 | Link, Decision Trace and Probe Value Corrections |
| Release 11 corrections | v0.11.2 | 2026-12-04 | Dropout Claim and Portal Corrections |
| Release 11 corrections | v0.11.3 | 2026-12-05 | Retired Wording Removed From Drafts |
| Release 11 corrections | v0.11.4 | 2026-12-05 | Current Title and Draft Claims |
