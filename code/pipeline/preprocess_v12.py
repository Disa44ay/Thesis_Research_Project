"""preprocess_v12.py - flag and remove unusual data before N3 (imported after common_v12).

Lives at MyDrive/Thesis_Project_v12/code/preprocess_v12.py. CPU only. Reads the N1 arrays (gsr_arrays) and the N1 window
tables (windows); never changes them. Writes a new folder artifacts/n1/preprocessed/ (cleaned arrays, flags log, window
tables with a keep_clean column, summary JSON). Original files stay as they are, so the history is preserved.

Rules (decision D9 in the Release 07 staging log; thresholds are constants below, set from Parts J, L, M and N):
  cell flags   (the cell is removed from presence_mask, the position value is left as it is)
    1 FAR    : more than FAR_M metres beyond a line
    2 EXTRA  : outside the pitch by more than one grid cell while its team has more than TEAM_MAX players present
    4 SPEED  : the slot moved faster than SPEED_MPS over SPEED_LAG_FRAMES frames (cells from the first to the last frame)
  frame flags  (the frame stays in the array; windows that contain it in the observation part are dropped)
    1 TEAM_LOW  : a team has TEAM_LOW_MAX or fewer players present after the cell flags
    2 TOTAL_LOW : fewer than TOTAL_LOW_MIN players present in total after the cell flags (an empty frame is included)
  window filter: keep_clean = usable and no flagged frame in [observation_start_frame, observation_end_frame)
"""
from __future__ import annotations

import json
from pathlib import Path

import common_v12 as C

PRE_DIR = C.N1_DIR / "preprocessed"
PITCH_HALF_X = 52.5
PITCH_HALF_Y = 34.0
GRID_X = 1.05
GRID_Y = 0.68
FAR_M = 5.0
TEAM_MAX = 11
TEAM_LOW_MAX = 8
TOTAL_LOW_MIN = 20
SPEED_MPS = 12.0
SPEED_LAG_FRAMES = 25
CELL_FAR, CELL_EXTRA, CELL_SPEED = 1, 2, 4
FRAME_TEAM_LOW, FRAME_TOTAL_LOW = 1, 2
THRESHOLDS = {"FAR_M": FAR_M, "TEAM_MAX": TEAM_MAX, "TEAM_LOW_MAX": TEAM_LOW_MAX, "TOTAL_LOW_MIN": TOTAL_LOW_MIN,
              "SPEED_MPS": SPEED_MPS, "SPEED_LAG_FRAMES": SPEED_LAG_FRAMES, "GRID_X": GRID_X, "GRID_Y": GRID_Y}


def _runs(b):
    import numpy as np
    x = np.concatenate([[0], b.astype(np.int8), [0]])
    d = np.diff(x)
    return list(zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1) - 1))


def team_present(mask, team_code):
    import numpy as np
    out = np.zeros((mask.shape[0], 2), dtype=np.int64)
    for t in (0, 1):
        cols = np.flatnonzero(np.asarray(team_code) == t)
        out[:, t] = mask[:, cols].sum(axis=1)
    return out


def cell_flags(positions, mask, team_code, speed_mps=SPEED_MPS, lag=SPEED_LAG_FRAMES):
    import numpy as np
    pos = np.nan_to_num(positions.astype(np.float64), nan=0.0)
    bx, by = np.abs(pos[..., 0]) - PITCH_HALF_X, np.abs(pos[..., 1]) - PITCH_HALF_Y
    outside = mask & ((bx > GRID_X) | (by > GRID_Y))
    far = mask & (np.maximum(bx, by) > FAR_M)
    tp = team_present(mask, team_code)
    per_slot_team = tp[:, np.asarray(team_code).astype(int)]
    extra = outside & (per_slot_team > TEAM_MAX)
    speed = np.zeros_like(mask, dtype=bool)
    if pos.shape[0] > lag:
        step = np.sqrt(((pos[lag:] - pos[:-lag]) ** 2).sum(axis=2))
        both = mask[lag:] & mask[:-lag]
        fast = both & (step / (lag / C.FPS) > speed_mps)
        for f0, s in zip(*np.nonzero(fast)):
            speed[f0:f0 + lag + 1, s] = True
        speed &= mask
    flags = (far.astype(np.uint8) * CELL_FAR) | (extra.astype(np.uint8) * CELL_EXTRA) | (speed.astype(np.uint8) * CELL_SPEED)
    return flags


def frame_flags(clean_mask, team_code):
    import numpy as np
    tp = team_present(clean_mask, team_code)
    low_team = (tp <= TEAM_LOW_MAX).any(axis=1)
    low_total = clean_mask.sum(axis=1) < TOTAL_LOW_MIN
    return (low_team.astype(np.uint8) * FRAME_TEAM_LOW) | (low_total.astype(np.uint8) * FRAME_TOTAL_LOW)


def clean_half(arrays: dict) -> dict:
    import numpy as np
    raw = arrays["presence_mask"].astype(bool)
    cf = cell_flags(arrays["positions_m"], raw, arrays["team_code"])
    clean = raw & (cf == 0)
    ff = frame_flags(clean, arrays["team_code"])
    out = {k: v for k, v in arrays.items() if k != "presence_mask"}
    out["presence_mask"] = clean
    out["presence_mask_raw"] = raw
    out["cell_flags"] = cf
    out["frame_flags"] = ff
    return out


def flag_rows(match_id: str, half: int, arrays: dict, cleaned: dict) -> list:
    import numpy as np
    rows = []
    cf, ff = cleaned["cell_flags"], cleaned["frame_flags"]
    pids = [str(v) for v in arrays["player_ids"]]
    pos = arrays["positions_m"]
    raw = arrays["presence_mask"].astype(bool)
    tp_raw = team_present(raw, arrays["team_code"])
    tp_clean = team_present(cleaned["presence_mask"], arrays["team_code"])
    for s in np.flatnonzero((cf > 0).any(axis=0)):
        for f0, f1 in _runs(cf[:, s] > 0):
            code = int(np.bitwise_or.reduce(cf[f0:f1 + 1, s]))
            seg = np.nan_to_num(pos[f0:f1 + 1, s].astype(np.float64), nan=0.0)
            bx = np.abs(seg[:, 0]) - PITCH_HALF_X
            by = np.abs(seg[:, 1]) - PITCH_HALF_Y
            rows.append({"match_id": match_id, "half": half, "level": "cell", "slot": int(s), "player_id": pids[s],
                         "first_frame": int(f0), "last_frame": int(f1), "frames": int(f1 - f0 + 1), "code": code,
                         "reason": "+".join(n for b, n in ((CELL_FAR, "FAR"), (CELL_EXTRA, "EXTRA"), (CELL_SPEED, "SPEED")) if code & b),
                         "max_beyond_line_m": round(float(np.maximum(bx, by).max()), 2)})
    for f0, f1 in _runs(ff > 0):
        code = int(np.bitwise_or.reduce(ff[f0:f1 + 1]))
        rows.append({"match_id": match_id, "half": half, "level": "frame", "slot": None, "player_id": None,
                     "first_frame": int(f0), "last_frame": int(f1), "frames": int(f1 - f0 + 1), "code": code,
                     "reason": "+".join(n for b, n in ((FRAME_TEAM_LOW, "TEAM_LOW"), (FRAME_TOTAL_LOW, "TOTAL_LOW")) if code & b),
                     "min_team_present_raw": int(tp_raw[f0:f1 + 1].min()), "min_team_present_clean": int(tp_clean[f0:f1 + 1].min())})
    return rows


def window_filter(win, frame_flag_by_half: dict):
    import numpy as np
    df = win.copy().reset_index(drop=True)
    n = len(df)
    flagged = np.zeros(n, dtype=np.int64)
    for (m, h), idx in df.groupby(["match_id", "half"]).groups.items():
        ff = np.asarray(frame_flag_by_half[(str(m), int(h))]) > 0
        cs = np.concatenate([[0], np.cumsum(ff.astype(np.int64))])
        pos = df.index.get_indexer(idx)
        s = df.observation_start_frame.values[pos]
        e = df.observation_end_frame.values[pos]
        if e.max() > len(ff):
            raise RuntimeError(f"{m} H{h}: window reaches frame {e.max()} but only {len(ff)} frames of flags")
        flagged[pos] = cs[e] - cs[s]
    usable = df.usable.fillna(False).astype(bool).to_numpy()
    df["flagged_obs_frames"] = flagged
    df["keep_clean"] = usable & (flagged == 0)
    return df


def class_counts(win, column: str):
    import collections
    cnt = collections.Counter()
    for row in win[win[column]].itertuples():
        for t in json.loads(row.baa_targets):
            cnt[t["label"]] += 1
    return {c: int(cnt.get(c, 0)) for c in C.BAA_10_CLASSES}


def run(matches=None, dest=None) -> dict:
    import numpy as np
    import pandas as pd
    dest = Path(dest or PRE_DIR)
    (dest / "gsr_arrays").mkdir(parents=True, exist_ok=True)
    (dest / "windows").mkdir(parents=True, exist_ok=True)
    rows, half_rows, win_tables, ff_by_half = [], [], [], {}
    for m in matches or C.ALL_MATCHES:
        halves = [h for h in C.HALVES if (C.ARRAYS_DIR / f"{m}_H{h}.npz").exists() and C.hold_status(m, h)["usable"]]
        if not halves:
            continue
        for h in halves:
            a = C.load_arrays(m, h)
            cl = clean_half(a)
            C.save_npz(dest / "gsr_arrays" / f"{m}_H{h}.npz", **cl)
            ff_by_half[(m, h)] = cl["frame_flags"]
            rows += flag_rows(m, h, a, cl)
            raw = a["presence_mask"].astype(bool)
            cf = cl["cell_flags"]
            half_rows.append({"match_id": m, "half": h, "frames": int(raw.shape[0]), "cells_present": int(raw.sum()),
                              "cells_far": int(((cf & CELL_FAR) > 0).sum()), "cells_extra": int(((cf & CELL_EXTRA) > 0).sum()),
                              "cells_speed": int(((cf & CELL_SPEED) > 0).sum()), "cells_removed": int((cf > 0).sum()),
                              "frames_team_low": int(((cl["frame_flags"] & FRAME_TEAM_LOW) > 0).sum()),
                              "frames_total_low": int(((cl["frame_flags"] & FRAME_TOTAL_LOW) > 0).sum()),
                              "frames_flagged": int((cl["frame_flags"] > 0).sum())})
        w = C.load_table(C.WINDOWS_DIR / m)
        w["match_id"] = w["match_id"].astype(str)
        w = w[w.half.isin(halves)]
        wc = window_filter(w, ff_by_half)
        C.save_table(wc, dest / "windows" / m)
        win_tables.append(wc)
    allw = pd.concat(win_tables, ignore_index=True)
    flags = pd.DataFrame(rows)
    halves_df = pd.DataFrame(half_rows)
    C.save_table(flags, dest / "flags_log")
    C.save_table(halves_df, dest / "flags_per_half")
    usable = allw.usable.fillna(False).astype(bool)
    by_match = (allw.assign(usable_b=usable).groupby("match_id")
                .agg(usable=("usable_b", "sum"), keep_clean=("keep_clean", "sum")).reset_index())
    by_match["dropped"] = by_match.usable - by_match.keep_clean
    allw["usable_b"] = usable
    before, after = class_counts(allw, "usable_b"), class_counts(allw, "keep_clean")
    per_class = pd.DataFrame({"class": C.BAA_10_CLASSES, "targets_before": [before[c] for c in C.BAA_10_CLASSES],
                              "targets_after": [after[c] for c in C.BAA_10_CLASSES]})
    per_class["targets_lost"] = per_class.targets_before - per_class.targets_after
    C.save_table(by_match, dest / "windows_dropped_per_match")
    C.save_table(per_class, dest / "class_targets_before_after")
    summary = {"created_utc": C.now_utc(), "thresholds": THRESHOLDS, "matches": sorted(set(allw.match_id)),
               "halves": int(len(halves_df)), "frames": int(halves_df.frames.sum()),
               "cells_present": int(halves_df.cells_present.sum()), "cells_removed": int(halves_df.cells_removed.sum()),
               "cells_far": int(halves_df.cells_far.sum()), "cells_extra": int(halves_df.cells_extra.sum()),
               "cells_speed": int(halves_df.cells_speed.sum()), "frames_flagged": int(halves_df.frames_flagged.sum()),
               "windows_usable": int(usable.sum()), "windows_keep_clean": int(allw.keep_clean.sum()),
               "windows_dropped": int(usable.sum() - allw.keep_clean.sum()),
               "class_targets_before": before, "class_targets_after": after,
               "lock_sha256": C.load_json(C.LOCK_PATH).get("lock_sha256")}
    C.save_json(summary, dest / "preprocess_summary.json")
    print(halves_df.to_string(index=False))
    print()
    print(by_match.to_string(index=False))
    print()
    print(per_class.to_string(index=False))
    print()
    print(json.dumps({k: v for k, v in summary.items() if k not in ("class_targets_before", "class_targets_after")}, indent=1))
    return summary


def verify(dest=None, matches=None) -> list:
    import numpy as np
    dest = Path(dest or PRE_DIR)
    problems = []
    for m in matches or C.ALL_MATCHES:
        for h in C.HALVES:
            p = dest / "gsr_arrays" / f"{m}_H{h}.npz"
            if not p.exists():
                continue
            a = C.load_arrays(m, h)
            b = C.load_arrays(m, h, root=dest / "gsr_arrays")
            tag = f"{m} H{h}"
            if a["positions_m"].shape != b["positions_m"].shape:
                problems.append(f"{tag}: shape changed")
                continue
            if not np.array_equal(a["positions_m"], b["positions_m"], equal_nan=True):
                problems.append(f"{tag}: positions changed")
            raw, clean = b["presence_mask_raw"].astype(bool), b["presence_mask"].astype(bool)
            if not np.array_equal(raw, a["presence_mask"].astype(bool)):
                problems.append(f"{tag}: stored raw mask differs from the N1 mask")
            if (clean & ~raw).any():
                problems.append(f"{tag}: cleaned mask has cells the raw mask did not")
            removed = raw & ~clean
            if not np.array_equal(removed, (b["cell_flags"] > 0) & raw):
                problems.append(f"{tag}: removed cells are not exactly the flagged cells")
            if (b["cell_flags"][~raw] > 0).any():
                problems.append(f"{tag}: cell flag on an absent cell")
            again = frame_flags(clean, b["team_code"])
            if not np.array_equal(again, b["frame_flags"]):
                problems.append(f"{tag}: frame flags do not match the cleaned mask")
        wp = dest / "windows" / m
        if wp.with_suffix(".parquet").exists() or wp.with_suffix(".csv").exists():
            w = C.load_table(wp)
            src = C.load_table(C.WINDOWS_DIR / m)
            src = src[src.half.isin(sorted(set(w.half)))]
            if len(w) != len(src):
                problems.append(f"{m}: window count changed {len(src)} -> {len(w)}")
            if w.keep_clean.astype(bool).sum() > w.usable.fillna(False).astype(bool).sum():
                problems.append(f"{m}: keep_clean exceeds usable")
    return problems
