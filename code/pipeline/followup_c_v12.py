"""followup_c_v12.py - video motion against game-state motion, per lag (imported after common_v12).

Lives at MyDrive/Thesis_Project_v12/code/followup_c_v12.py. Read-only: verified video files and N1 arrays. Results go
to DIAG_DIR/followup_v12/.

Question: does the GSR frame index in v1.2 (which the release notes say equals the video frame index) really line up
with the decoded video? The panorama camera is fixed, so the mean absolute pixel change between consecutive frames
rises when players move fast. The mean player speed in the GSR arrays does the same. Correlating the two series at
lag -60..+60 frames shows where they line up.
  lag L: video motion at decoded frame i is compared with game-state motion at GSR index i + L.
  L = 0        : GSR index equals video index (what v1.2 states).
  L = +dropped : GSR index still carries the frames before the video start (the old GSR numbering).
It reports correlations only. A weak peak (see peak_r) means the test could not see the alignment, not that the
alignment is wrong.
"""
from __future__ import annotations

from pathlib import Path

import common_v12 as C

MAX_LAG = 60
SMOOTH = 5
DETREND = 51
SEGMENTS = ((3000, 6000), (30000, 6000))
DEFAULT_HALVES = (("117093", 1), ("118575", 2), ("128058", 1))
MIN_PLAYERS = 8
WIDTH = 512


def out_dir() -> Path:
    d = C.DIAG_DIR / "followup_v12"
    d.mkdir(parents=True, exist_ok=True)
    return d


def save_table(df, name: str, tag: str) -> Path:
    return C._atomic_write_bytes(out_dir() / f"{name}_{tag}.csv", lambda tmp: df.to_csv(tmp, index=False))


def video_motion(path, segments=SEGMENTS, width: int = WIDTH) -> dict:
    """{start: array} of mean absolute grey-level change between frame i-1 and frame i, one value per decoded frame
    index i in [start, start + n). Decodes sequentially from frame 0 so the frame index is exact."""
    import cv2
    import numpy as np
    cap = cv2.VideoCapture(str(path))
    if not cap.isOpened():
        raise RuntimeError(f"cannot open video {path}")
    segs = sorted(segments)
    out = {}
    idx, prev = 0, None
    try:
        for start, n in segs:
            if start < idx:
                raise RuntimeError("segments overlap")
            while idx < start - 1:
                if not cap.grab():
                    raise RuntimeError(f"video ended at frame {idx} before segment start {start}")
                idx += 1
            series = np.full(n, np.nan)
            prev = None
            while idx < start + n:
                ok, frame = cap.read()
                if not ok:
                    break
                g = cv2.cvtColor(cv2.resize(frame, (width, max(1, int(frame.shape[0] * width / frame.shape[1]))),
                                            interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY).astype(np.float32)
                if prev is not None and idx >= start:
                    series[idx - start] = float(np.abs(g - prev).mean())
                prev = g
                idx += 1
            out[start] = series
    finally:
        cap.release()
    return out


def state_motion(pos, mask, start: int, n: int, min_players: int = MIN_PLAYERS):
    """Mean distance (m) moved per frame by players present in both frame i-1 and frame i, for i in [start, start+n)."""
    import numpy as np
    F = pos.shape[0]
    out = np.full(n, np.nan)
    lo, hi = max(start, 1), min(start + n, F)
    if hi <= lo:
        return out
    a, b = pos[lo - 1:hi - 1].astype(float), pos[lo:hi].astype(float)
    both = mask[lo - 1:hi - 1] & mask[lo:hi]
    d = np.sqrt(((b - a) ** 2).sum(axis=2))
    d = np.where(both, d, np.nan)
    cnt = both.sum(axis=1)
    with np.errstate(invalid="ignore"):
        m = np.nanmean(np.where(cnt[:, None] >= min_players, d, np.nan), axis=1)
    out[lo - start:hi - start] = m
    return out


def prep(x, smooth: int = SMOOTH, detrend: int = DETREND):
    import numpy as np
    x = np.asarray(x, float).copy()
    good = np.isfinite(x)
    if good.sum() < 10:
        return np.full(len(x), np.nan)
    x[~good] = np.interp(np.flatnonzero(~good), np.flatnonzero(good), x[good])
    k = np.ones(smooth) / smooth
    s = np.convolve(np.pad(x, (smooth // 2, smooth - 1 - smooth // 2), mode="edge"), k, mode="valid")
    t = np.convolve(np.pad(s, (detrend // 2, detrend - 1 - detrend // 2), mode="edge"), np.ones(detrend) / detrend, mode="valid")
    z = s - t
    sd = z.std()
    return z / sd if sd > 0 else np.full(len(z), np.nan)


def lag_correlation(v, g_full, start: int, max_lag: int = MAX_LAG):
    """Pearson r between video series v (frames start..start+n) and the game-state series at frame + lag."""
    import numpy as np
    n = len(v)
    lags = np.arange(-max_lag, max_lag + 1)
    r = np.full(len(lags), np.nan)
    for j, L in enumerate(lags):
        lo, hi = start + L, start + L + n
        if lo < 0 or hi > len(g_full):
            continue
        g = g_full[lo:hi]
        if np.isfinite(g).all() and np.isfinite(v).all() and g.std() > 0 and v.std() > 0:
            r[j] = float(np.corrcoef(v, g)[0, 1])
    return lags, r


def summarize_corr(lags, r, dropped: int | None = None) -> dict:
    import numpy as np
    if not np.isfinite(r).any():
        return {"best_lag": None, "peak_r": None, "r_lag0": None, "r_lag_plus_dropped": None,
                "r_lag_minus_dropped": None, "second_r": None}
    i = int(np.nanargmax(r))
    ix = {int(l): j for j, l in enumerate(lags)}

    def at(d):
        return round(float(r[ix[d]]), 3) if d is not None and d in ix and np.isfinite(r[ix[d]]) else None
    far = [float(r[j]) for j in np.argsort(-np.nan_to_num(r, nan=-9)) if abs(lags[j] - lags[i]) > 3 and np.isfinite(r[j])]
    return {"best_lag": int(lags[i]), "peak_r": round(float(r[i]), 3), "r_lag0": at(0),
            "r_lag_plus_dropped": at(dropped) if dropped else None,
            "r_lag_minus_dropped": at(-dropped) if dropped else None,
            "second_r": round(far[0], 3) if far else None}


def video_gsr_lag_all(halves=DEFAULT_HALVES, segments=SEGMENTS, max_lag: int = MAX_LAG) -> tuple:
    import numpy as np
    import pandas as pd
    rows, curves = [], {}
    for m, h in halves:
        key = f"videos/{m}/{m}_panorama_{C.HALF_SUFFIX[h]}_half.mp4"
        dropped = int(C.RELEASE_HALF_FACTS[(m, h)][1])
        ap = C.ARRAYS_DIR / f"{m}_H{h}.npz"
        if not ap.exists():
            print(f"{m} H{h}: no N1 array file, skipped")
            continue
        a = C.load_arrays(m, h)
        p = None
        try:
            p = C.fetch_verified(key)
            vm = video_motion(p, segments)
        except Exception as exc:
            print(f"{m} H{h}: video not usable: {type(exc).__name__}: {str(exc)[:160]}")
            rows.append({"match_id": m, "half": h, "segment_start": None, "dropped_before_frames": dropped,
                         "status": f"VIDEO_ERROR {type(exc).__name__}"})
            continue
        finally:
            if p is not None:
                C.release(p)
        g_all = state_motion(a["positions_m"], a["presence_mask"], 0, a["positions_m"].shape[0])
        g_full = prep(g_all)
        for start, n in segments:
            v = prep(vm[start])
            lags, r = lag_correlation(v, g_full, start, max_lag)
            s = summarize_corr(lags, r, dropped)
            rows.append({"match_id": m, "half": h, "segment_start": start, "dropped_before_frames": dropped,
                         "status": "OK" if s["best_lag"] is not None else "NO_DATA", **s})
            curves[f"{m}_H{h}_{start}"] = [None if not np.isfinite(x) else round(float(x), 4) for x in r]
    df = pd.DataFrame(rows)
    print(df.to_string(index=False))
    print("\nReading: r is the correlation between video motion at frame i and game-state motion at index i + lag. "
          "lag 0 = GSR index equals video index (v1.2). lag +dropped = GSR index still counts the frames before the "
          "video start. peak_r near 0.1 or lower means the test saw no clear alignment.")
    return df, curves
