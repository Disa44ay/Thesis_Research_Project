---
type: diagram
status: active
purpose: "The B0–B5 model family as trained: one shared spine, inputs switched by flags."
created: 2026-10-14
release: "Release 07"
related_document: "[[28_model_training/B0_B5_ARCHITECTURE]]"
---

# B0–B5 model family — Release 07

Rendering: Obsidian draws the mermaid block below directly. No PNG export was
made for Release 07 (the renderer could not be installed in the packaging
environment); export one from Obsidian if a static image is needed.

```mermaid
flowchart LR
    subgraph IN["Inputs per 30 s window"]
        V["N2 visual features<br/>5 FPS x 512 (ResNet-18, frozen)"]
        S["Player state from GSR<br/>pos, vel, presence, role, team"]
        R["Pairwise relations<br/>B4: 595 x 3 flat, padded to 35<br/>B5: graph on native slots"]
    end

    subgraph SPINE["Shared spine (one config-driven class)"]
        F["Fusion of enabled branches"]
        T["Temporal Transformer encoder"]
        D["Query decoder<br/>actionness, class, time"]
        H["Hungarian matching<br/>cost 1.0 / 1.0"]
    end

    V -->|B1, B3, B4, B5| F
    S -->|B2, B3, B4, B5| F
    R -->|B4 flat, B5 graph| F
    F --> T --> D --> H

    B0["B0: class frequency + mean time<br/>(no learned weights)"]
```

| Variant | visual | state | relations | params |
|---|---|---|---|---|
| B0 | – | – | – | 0 |
| B1 | yes | – | – | 1,410,191 |
| B2 | – | yes | – | 1,349,967 |
| B3 | yes | yes | – | 1,448,527 |
| B4 | yes | yes | flat | 1,587,535 |
| B5 | yes | yes | graph | 1,531,855 |
