---
type: failure
status: fixed
release: "Release 07"
date: 2026-09-24
evidence: SECONDARY
sources:
  - "claude/V12_TRACK_README.md, 'First real run' and 'Follow-up results'"
related:
  - "[[30_failures_and_fixes/FAILURES_INDEX]]"
  - "[[27_data_pipeline_execution/V12_CLOCK_ALIGNMENT_EVIDENCE]]"
---

# Two weak checks in the first v1.2 checks notebook

## 1. Corner-origin coordinate bound

- Symptom: 20 WARNs on array coordinates in `N1_N2_v12_independent_checks.ipynb`.
- Cause: the bound assumed corner-origin coordinates; the data is
  centre-origin (±52.5 × ±34 m).
- Fix: `checks_v12.py` uses a centre-origin bound (WARN beyond 30 m outside).
  The notebook copy on Drive still has the old bound; its 20 WARNs are known
  false alarms.

## 2. Ball timing test that could not fail

- Symptom: Part I.6 (±5 frames, single-frame differences) found nothing usable
  on real data, and its synthetic validation would have passed whatever the
  data looked like.
- Fix: replaced by follow-up A, a ±60-frame test checked against a known
  injected lag.

**Lesson:** a validation that cannot fail on synthetic data validates nothing.
