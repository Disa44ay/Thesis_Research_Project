"""followup_b_v12.py - player-to-ball distance against frame lag (imported after common_v12).

Lives at MyDrive/Thesis_Project_v12/code/followup_b_v12.py. Read-only: verified BAS and ball files, N1 arrays.
Results go to DIAG_DIR/followup_v12/.

Question: in the 14 halves whose video starts at 1 s (25-27 frames dropped before the video start), v1.0 placed each
ball-action event about 25 frames earlier on the game-state timeline than v1.2 does (the v1.0 code counted the event
time from the start of the annotation, v1.2 counts BAS positions from the first video frame, and the v1.0 to v1.2
census shows the numbers themselves barely moved). At a real ball action some player is on the ball. So at the
correct alignment the distance from the ball (at the event frame) to the nearest player should be smallest. This
measures that distance at event frame + lag for lag -60..+60, in v1.2 frame indices:
  lag 0    = the v1.2 placement
  lag -25  = the v1.0 placement in the halves that dropped 25 frames
It reports distances only. Limit: the v1.2 notes say the ball is anchored at annotated events; if the anchor
position was taken from a player's position at the annotated frame, a sharp dip at lag 0 (median well under 1 m)
would appear whatever the true clock is, and this test could not separate the two clocks. The size of the dip at
lag 0 is printed so that case can be recognised.
"""
from __future__ import annotations

from pathlib import Path

import common_v12 as C

MAX_LAG = 60
POOL_LAGS = (-30, -27, -25, -23, -20, -10, -5, -3, -2, -1, 0, 1, 2, 3, 5, 10, 20, 23, 25, 27, 30)
LONG_DROP = 20
NO_DROP = 5


def out_dir() -> Path:
    d = C.DIAG_DIR / "followup_v12"
    d.mkdir(parents=True, exist_ok=True)
    return d


def save_table(df, name: str, tag: str) -> Path:
    return C._atomic_write_bytes(out_dir() / f"{name}_{tag}.csv", lambda tmp: df.to_csv(tmp, index=False))


def save_curves(curves: dict, name: str, tag: str) -> Path:
    return C.save_json(curves, out_dir() / f"{name}_{tag}.json")


def nearest_player_curve(pos, mask, bx, by, event_frames0, max_lag: int = MAX_LAG):
    """Median over events of the distance (m) from the ball at the event frame to the nearest present player at
    event frame + lag. Returns (lags, curve, n_events_used)."""
    import numpy as np
    F = pos.shape[0]
    ev = np.asarray(sorted({int(f) for f in event_frames0}), dtype=int)
    ev = ev[(ev - max_lag >= 0) & (ev + max_lag < F)]
    bxy = np.stack([np.asarray(bx, float)[ev], np.asarray(by, float)[ev]], axis=1) if len(ev) else np.zeros((0, 2))
    ok = np.isfinite(bxy).all(axis=1)
    ev, bxy = ev[ok], bxy[ok]
    lags = np.arange(-max_lag, max_lag + 1)
    if len(ev) == 0:
        return lags, np.full(len(lags), np.nan), 0
    curve = np.full(len(lags), np.nan)
    for i, L in enumerate(lags):
        P = pos[ev + L].astype(float)
        M = mask[ev + L]
        d = np.sqrt(((P - bxy[:, None, :]) ** 2).sum(axis=2))
        d = np.where(M & np.isfinite(d), d, np.inf).min(axis=1)
        d = d[np.isfinite(d)]
        if len(d):
            curve[i] = float(np.median(d))
    return lags, curve, len(ev)


def summarize_dip(lags, curve, dropped: int | None = None) -> dict:
    import numpy as np
    if not np.isfinite(curve).any():
        return {"best_lag": None, "d_best_m": None, "d_lag0_m": None, "d_lag_minus_dropped_m": None,
                "d_lag_plus_dropped_m": None, "baseline_m": None, "depth_ratio": None}
    base = float(np.nanmedian(curve))
    i = int(np.nanargmin(curve))
    ix = {int(l): j for j, l in enumerate(lags)}

    def at(d):
        return round(float(curve[ix[d]]), 3) if d is not None and d in ix else None
    return {"best_lag": int(lags[i]), "d_best_m": round(float(curve[i]), 3), "d_lag0_m": at(0),
            "d_lag_minus_dropped_m": at(-dropped) if dropped else None,
            "d_lag_plus_dropped_m": at(dropped) if dropped else None,
            "baseline_m": round(base, 3), "depth_ratio": round(base / float(curve[i]), 3) if curve[i] > 0 else None}


def player_ball_lag_all(matches=None, max_lag: int = MAX_LAG) -> tuple:
    import numpy as np
    import pandas as pd
    rows, curves = [], {}
    held = set(getattr(C, "QUARANTINED_MATCHES", {}) or {}) | {"132831", "132877"}
    for m in matches or C.ALL_MATCHES:
        bp = C.fetch_verified(f"bas/{m}/{m}_12_class_events.json")
        try:
            bas, _ = C.load_bas_v12(bp)
        finally:
            C.release(bp)
        for h in C.HALVES:
            ap = C.ARRAYS_DIR / f"{m}_H{h}.npz"
            if not ap.exists():
                print(f"{m} H{h}: no N1 array file, skipped")
                continue
            p = C.fetch_verified(f"ball/{m}_{C.HALF_SUFFIX[h]}_ball.npz")
            try:
                b = C.load_ball(p)
            finally:
                C.release(p)
            a = C.load_arrays(m, h)
            ev = bas[(bas.half == h) & bas.frame.notna()].frame.astype(int).to_numpy() - 1
            lags, curve, n = nearest_player_curve(a["positions_m"], a["presence_mask"], b["x"], b["y"], ev, max_lag)
            dropped = int(C.RELEASE_HALF_FACTS[(m, h)][1])
            rows.append({"match_id": m, "half": h, "held": m in held, "events_used": n,
                         "dropped_before_frames": dropped, **summarize_dip(lags, curve, dropped)})
            curves[f"{m}_H{h}"] = [None if not np.isfinite(v) else round(float(v), 4) for v in curve]
    df = pd.DataFrame(rows)
    print(df.to_string(index=False))
    print("\nReading: d_* are median metres from the ball at the event frame to the nearest player at event frame + lag. "
          "best_lag is where that distance is smallest; baseline_m is the median over all lags; depth_ratio = baseline / "
          "d_best (about 1 means no dip). lag 0 is the v1.2 placement; lag -dropped is the v1.0 placement.")
    return df, curves


def pooled_table(curves: dict, table, lags=POOL_LAGS, max_lag: int = MAX_LAG) -> "pd.DataFrame":
    import numpy as np
    import pandas as pd
    t = table[~table.held]
    groups = {f"dropped >= {LONG_DROP} frames": t[t.dropped_before_frames >= LONG_DROP],
              f"dropped <= {NO_DROP} frames": t[t.dropped_before_frames <= NO_DROP]}
    rows = []
    for name, g in groups.items():
        cs = []
        for r in g.itertuples():
            c = np.array([np.nan if v is None else v for v in curves[f"{r.match_id}_H{r.half}"]], float)
            if np.isfinite(c).any():
                cs.append(c)
        if not cs:
            continue
        pooled = np.nanmedian(np.stack(cs), axis=0)
        row = {"group": name, "halves": len(cs)}
        for L in lags:
            row[f"lag{L:+d}"] = round(float(pooled[L + max_lag]), 3)
        row["best_lag"] = int(np.nanargmin(pooled) - max_lag)
        rows.append(row)
    df = pd.DataFrame(rows)
    print(df.T.to_string(header=False))
    return df
