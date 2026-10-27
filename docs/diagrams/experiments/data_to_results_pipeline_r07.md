---
type: diagram
status: active
purpose: "What actually ran between Release 06 and Release 07: v1.0 track, dataset drift, v1.2 track, training and aggregation."
created: 2026-10-14
release: "Release 07"
related_document: "[[27_data_pipeline_execution/DATA_PIPELINE_INDEX]]"
---

# Data-to-results pipeline as executed — Release 07

Rendering: Obsidian draws the mermaid block below directly. No PNG export was
made for Release 07 (the renderer could not be installed in the packaging
environment); export one from Obsidian if a static image is needed.

```mermaid
flowchart TB
    subgraph V10["v1.0 track (Thesis_Project, common.py 0.4.0)"]
        A1["N1 v1.0<br/>8 matches, 8,897 usable windows<br/>2026-09-22"] --> A2["N2 v1.0<br/>16 halves, A100<br/>2026-09-23"]
    end

    A2 --> DR["Dataset revised upstream<br/>v1.1, v1.2"]

    subgraph V12["v1.2 track (Thesis_Project_v12, common_v12.py 0.5.x)"]
        L["Release lock<br/>commit 325bd4c5, 197 files"] --> B1["N1 v1.2 + checks<br/>follow-ups A-E, Parts J-N"]
        B1 --> RU["N2 reuse check<br/>16/16 PASS"]
        B1 --> HT["Held-match test T1-T6<br/>132831 EXCLUDE, 132877 RELEASE"]
        HT --> N2N["N2 for 132877"]
        RU --> D9["D9 cleaning (N1c-v2)<br/>9,972 -> 9,928 windows"]
        N2N --> D9
        D9 --> PF["N3_PreFlight<br/>census, weights, 5 folds"]
        PF --> PR["N3_Prep<br/>derived state, relations"]
        PR --> TR["N3_Train<br/>B0-B5 x 5 folds<br/>2026-10-02/03"]
        TR --> N4["N4<br/>official scorer, Wilcoxon, diagnostics"]
        TR --> DE["Data-efficiency study"]
        PR --> GC["GSR zero-offset pixel check"]
    end

    DR --> L
    A2 -. "features reused by row index" .-> RU
```
