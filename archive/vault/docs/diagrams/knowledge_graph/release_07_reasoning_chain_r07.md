---
type: diagram
status: active
purpose: "Goal → constraint → decision → implementation → experiment → result chain for Release 07, as note links."
created: 2026-10-14
release: "Release 07"
related_document: "[[KNOWLEDGE_GRAPH]]"
---

# Release 07 reasoning chain

Rendering: Obsidian draws the mermaid block below directly. No PNG export was
made for Release 07 (the renderer could not be installed in the packaging
environment); export one from Obsidian if a static image is needed.

```mermaid
flowchart TD
    G["RQ1 / RQ2"] --> C1["Constraint: small data, 27 HEADER"]
    G --> C2["Constraint: borrowed GPU, 10-day window"]
    C1 --> D1["Keep capacity small"]
    C1 --> D2["5-fold grouped CV"]
    C1 --> D3["sqrt weights, 10x cap"]
    C2 --> D4["Build order by RQ"]
    C2 --> D5["Scope cuts"]
    DS["Dataset drift"] --> D6["v1.2 track + lock"]
    D6 --> D7["Option B held matches"]
    D7 --> I["N3_Prep / N3_Train"]
    D1 --> I
    D2 --> I
    D3 --> I
    D4 --> I
    I --> E["B0-B5 x 5 folds"]
    E --> R1["RQ1: trend, n.s."]
    E --> R2["RQ2: no overall gain, class-conditional"]
    R1 --> LIM["Limitations register"]
    R2 --> LIM
```

Note links for each box:

- RQ1 / RQ2 → [[29_results_and_evidence/RQ1_ANSWER]], [[29_results_and_evidence/RQ2_ANSWER]]
- Keep capacity small → [[14_decisions/2026-10-01 - Keep Model Capacity Small]]
- 5-fold grouped CV → [[14_decisions/2026-09-30 - Five Fold Grouped Cross Validation]]
- sqrt weights → [[14_decisions/2026-09-30 - Class Weights Sqrt Inverse Capped 10x]]
- Build order → [[14_decisions/2026-10-01 - Build Order Follows RQ Dependency]]
- Scope cuts → [[14_decisions/2026-10-01 - Thesis Scope Cuts]]
- Dataset drift → [[27_data_pipeline_execution/DATASET_RELEASE_DRIFT_V10_TO_V12]]
- v1.2 track + lock → [[14_decisions/2026-09-24 - D1 Separate v1.2 Track]], [[27_data_pipeline_execution/V12_RELEASE_LOCK]]
- Option B → [[14_decisions/2026-09-29 - Held Matches Option B]]
- N3_Prep / N3_Train → [[28_model_training/N3_PREP]], [[28_model_training/TRAINING_INFRASTRUCTURE]]
- B0–B5 → [[29_results_and_evidence/B0_B5_MAIN_PROTOCOL_RESULTS]]
- Limitations → [[31_defensibility_and_positioning/LIMITATIONS_REGISTER]]
