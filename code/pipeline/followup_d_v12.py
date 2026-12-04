"""followup_d_v12.py - class tables, event-time sanity and null scan before N3 (imported after common_v12).

Lives at MyDrive/Thesis_Project_v12/code/followup_d_v12.py. Read-only: verified ball-action files and the N1 window
tables. Results go to DIAG_DIR/followup_v12/. CPU only, a few minutes.

1. class_tables: the real class list, events per class, events per class per match, and the number of window targets
   per class per match that N3 will actually see (usable windows only).
2. event_time_sanity: per half, events with a half label outside 1 and 2, negative positions, or positions beyond the
   end of the video, plus the largest position against the video length.
3. windows_null_scan: null counts per column in every N1 window table.
4. offpitch_pattern: how players outside the pitch are distributed (how many at once, for how long, which player
   slots, how far, near which events) and how many cells three candidate masking rules would remove.
"""
from __future__ import annotations

import json
from pathlib import Path

import common_v12 as C

RARE_BELOW = 10
PITCH_HALF_X = 52.5
PITCH_HALF_Y = 34.0
GRID_X = 1.05
GRID_Y = 0.68
FAR_M = 5.0
NEAR_EVENT_FRAMES = 125
TAKER_CLASSES = ("THROW IN", "OUT", "FREE KICK")


def out_dir() -> Path:
    d = C.DIAG_DIR / "followup_v12"
    d.mkdir(parents=True, exist_ok=True)
    return d


def save_table(df, name: str, tag: str) -> Path:
    return C._atomic_write_bytes(out_dir() / f"{name}_{tag}.csv", lambda tmp: df.to_csv(tmp, index=False))


def held_matches() -> set:
    return {m for m in C.ALL_MATCHES if not C.hold_status(m)["usable"]}


def load_all_bas(matches=None):
    import pandas as pd
    frames = []
    for m in matches or C.ALL_MATCHES:
        p = C.fetch_verified(f"bas/{m}/{m}_12_class_events.json")
        try:
            df, meta = C.load_bas_v12(p)
        finally:
            C.release(p)
        df["match_id"] = m
        frames.append(df)
    return pd.concat(frames, ignore_index=True)


def class_tables(bas, matches=None) -> tuple:
    import pandas as pd
    held = held_matches()
    expected = set(C.SOCCERTRACK_12_CLASSES)
    b = bas[(bas.half.isin(C.HALVES)) & (~bas.dup_extra)]
    labels = sorted(b.label.dropna().unique().tolist())
    unexpected = [l for l in labels if l not in expected]
    missing = [l for l in C.SOCCERTRACK_12_CLASSES if l not in labels]
    print(f"labels seen ({len(labels)}): {labels}")
    print("not in the 12-class list:", unexpected or "none", "| 12-class labels never seen:", missing or "none")
    ms = list(matches or C.ALL_MATCHES)
    usable = [m for m in ms if m not in held]
    per = b.groupby(["label", "match_id"]).size().unstack(fill_value=0).reindex(columns=ms, fill_value=0)
    per.insert(0, "in_BAA_10", [l in C.BAA_CLASS_TO_INDEX for l in per.index])
    per["total_usable_matches"] = per[usable].sum(axis=1)
    per["matches_with_zero"] = (per[usable] == 0).sum(axis=1)
    per["min_in_a_match"] = per[usable].min(axis=1)
    print("\nevents per class per match (duplicates removed; held matches:", sorted(held), ")")
    print(per.to_string())
    win_rows = {}
    for m in usable:
        w = C.load_table(C.WINDOWS_DIR / m)
        u = w[w.usable.fillna(False).astype(bool)] if "usable" in w else w
        counts = {}
        for js in u.baa_targets:
            for t in json.loads(js):
                counts[t["label"]] = counts.get(t["label"], 0) + 1
        win_rows[m] = counts
    wt = pd.DataFrame(win_rows).fillna(0).astype(int).reindex(C.BAA_10_CLASSES).fillna(0).astype(int)
    wt["total"] = wt.sum(axis=1)
    wt["matches_with_zero"] = (wt[usable] == 0).sum(axis=1)
    wt["min_in_a_match"] = wt[usable].min(axis=1)
    print("\nwindow targets per class per match (usable windows only, the labels N3 trains and evaluates on)")
    print(wt.to_string())
    rare = wt[(wt.min_in_a_match < RARE_BELOW)]
    print(f"\nclasses with fewer than {RARE_BELOW} window targets in at least one usable match:",
          {c: int(r.min_in_a_match) for c, r in rare.iterrows()} or "none")
    problems = []
    if unexpected:
        problems.append(("WARN", f"labels outside the 12-class list: {unexpected}"))
    return per, wt, problems


def event_time_sanity(bas) -> tuple:
    import pandas as pd
    rows, problems = [], []
    for m in C.ALL_MATCHES:
        for h in C.HALVES:
            e = bas[(bas.match_id == m) & (bas.half == h)]
            v = int(C.RELEASE_HALF_FACTS[(m, h)][4])
            end_ms = v * 40
            r = {"match_id": m, "half": h, "events": len(e), "min_position_ms": int(e.position_ms.min()),
                 "max_position_ms": int(e.position_ms.max()), "video_length_ms": end_ms,
                 "negative": int((e.position_ms < 0).sum()), "beyond_video": int((e.position_ms > end_ms).sum())}
            rows.append(r)
            if r["negative"] or r["beyond_video"]:
                problems.append(("WARN", f"{m} H{h}: {r['negative']} event(s) before 0 ms and {r['beyond_video']} beyond the video end"))
        bad_half = bas[(bas.match_id == m) & (~bas.half.isin(C.HALVES))]
        if len(bad_half):
            problems.append(("WARN", f"{m}: {len(bad_half)} event(s) with a half label outside 1 and 2"))
    df = pd.DataFrame(rows)
    print(df.to_string(index=False))
    for s, t in problems:
        print(f"  [{s}] {t}")
    print(f"event-time sanity: {len(problems)} item(s) to look at")
    return df, problems


def windows_null_scan(matches=None) -> tuple:
    import pandas as pd
    rows, problems = [], []
    for m in matches or C.ALL_MATCHES:
        w = C.load_table(C.WINDOWS_DIR / m)
        nulls = {c: int(w[c].isna().sum()) for c in w.columns if int(w[c].isna().sum())}
        expected_null = {"exclusion_reason", "hold_reason"}
        unexpected = {c: n for c, n in nulls.items() if c not in expected_null}
        rows.append({"match_id": m, "windows": len(w), "columns": len(w.columns),
                     "columns_with_nulls": ", ".join(f"{c}:{n}" for c, n in nulls.items()) or "none",
                     "unexpected": ", ".join(f"{c}:{n}" for c, n in unexpected.items()) or "none"})
        if unexpected:
            problems.append(("WARN", f"{m}: unexpected nulls {unexpected}"))
    df = pd.DataFrame(rows)
    print(df.to_string(index=False))
    print("null scan: exclusion_reason and hold_reason are empty for usable halves by design; anything else listed is unexpected")
    return df, problems


def _runs(b):
    import numpy as np
    x = np.concatenate([[0], b.astype(np.int8), [0]])
    d = np.diff(x)
    starts, ends = np.flatnonzero(d == 1), np.flatnonzero(d == -1)
    return ends - starts


def offpitch_pattern(bas=None, matches=None) -> tuple:
    """Per half: frames with 1, 2, 3 or more players outside the pitch, how long those episodes last, the players
    that are outside most often, and the share of cells that three masking rules would remove:
      R1 far only            : outside by more than 5 m
      R2 count rule          : outside, in a frame where two or more players are outside (one outside is kept)
      R3 both                : R1 or R2
    'Outside' means beyond the lines by more than one grid cell (1.05 m in x, 0.68 m in y)."""
    import numpy as np
    import pandas as pd
    rows = []
    for m in matches or C.ALL_MATCHES:
        for h in C.HALVES:
            ap = C.ARRAYS_DIR / f"{m}_H{h}.npz"
            if not ap.exists():
                continue
            a = C.load_arrays(m, h)
            pos, mask = a["positions_m"], a["presence_mask"]
            F = pos.shape[0]
            x, y = np.nan_to_num(pos[..., 0], nan=0.0), np.nan_to_num(pos[..., 1], nan=0.0)
            bx, by = np.abs(x) - PITCH_HALF_X, np.abs(y) - PITCH_HALF_Y
            outside = mask & ((bx > GRID_X) | (by > GRID_Y))
            far = mask & (np.maximum(bx, by) > FAR_M)
            n_out = outside.sum(axis=1)
            multi = n_out >= 2
            r2 = outside & multi[:, None]
            r3 = far | r2
            cells = int(mask.sum())
            per_slot = outside.sum(axis=0)
            top = np.sort(per_slot)[::-1][:3]
            run1, run2 = _runs(n_out == 1), _runs(multi)
            near = np.zeros(F, dtype=bool)
            if bas is not None:
                ev = bas[(bas.match_id == m) & (bas.half == h) & bas.label.isin(TAKER_CLASSES) & bas.frame.notna()]
                for f in ev.frame.astype(int).to_numpy() - 1:
                    near[max(0, f - NEAR_EVENT_FRAMES):min(F, f + NEAR_EVENT_FRAMES + 1)] = True
            one = n_out == 1
            rows.append({
                "match_id": m, "half": h, "held": not C.hold_status(m, h)["usable"],
                "frames_with_1_out": int(one.sum()), "frames_with_2_out": int((n_out == 2).sum()),
                "frames_with_3plus_out": int((n_out >= 3).sum()),
                "median_secs_1_out": round(float(np.median(run1)) / 25, 2) if len(run1) else None,
                "median_secs_2plus_out": round(float(np.median(run2)) / 25, 2) if len(run2) else None,
                "top3_slot_outside_frames": ",".join(str(int(v)) for v in top),
                "pct_frames_1_out_near_taker_events": round(100 * float(near[one].mean()), 1) if one.any() else None,
                "pct_all_frames_near_taker_events": round(100 * float(near.mean()), 1),
                "pct_cells_outside": round(100 * outside.sum() / cells, 3),
                "pct_masked_R1_far": round(100 * far.sum() / cells, 3),
                "pct_masked_R2_count": round(100 * r2.sum() / cells, 3),
                "pct_masked_R3_both": round(100 * r3.sum() / cells, 3)})
    df = pd.DataFrame(rows)
    print(df.to_string(index=False))
    print("\nReading: an episode with exactly one player outside for a few seconds and near a throw-in, out or free-kick event "
          "looks like a taker; a slot that is outside for thousands of frames looks like a substitute or staff member "
          "(top3_slot_outside_frames). pct_frames_1_out_near_taker_events well above pct_all_frames_near_taker_events "
          "supports the taker reading.")
    return df, []
