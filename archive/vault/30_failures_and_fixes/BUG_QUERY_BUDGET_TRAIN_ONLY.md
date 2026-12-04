---
type: failure
status: guarded
release: "Release 07"
date: 2026-10-02
evidence: SECONDARY
sources:
  - "Project memory overview.md, 'Second real bug fixed in final 2026-10-02 review'"
related:
  - "[[28_model_training/B0_B5_ARCHITECTURE]]"
---

# Query budget sized from the train fold only

- **Risk:** `fold_n_queries()` set `n_queries = train-fold max
  baa_action_count + 5`. A test window with more events than that would leave
  extra events unmatched; scipy accepts the rectangular matrix silently, so
  recall would have an artificial ceiling with no error.
- **Fix:** assert at fold setup that the query budget also covers the test
  fold's maximum.
- **Impact:** found in review before final runs; no evidence it ever fired.
