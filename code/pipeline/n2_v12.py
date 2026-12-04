"""n2_v12.py - N2 visual-feature extraction for the SoccerTrack v2 v1.2 track (GPU).

Lives at: MyDrive/Thesis_Project_v12/code/n2_v12.py
Import in the N2 notebook as: import n2_v12 as N2 (after import common_v12 as C)

Written 2026-09-29 to extract 132877's visual features after the held-match decision
(Option B: release 132877, exclude 132831 - see GOVERNANCE_CONFLICT_RESOLUTION_2026-09-28.md).

Ported from common.py v0.4.0 (the v1.0 track), which ran N2 for all 16 usable v1.0
halves on 2026-09-23. The pure-computation functions are ported here - no fetch/download
logic. Downloading stays on common_v12.fetch_verified() so 132877's video comes through
the pinned, hash-verified v1.2 path, not v1.0's unverified fetch(). Reason: common_v12.py's
fetch_verified() checks every file's size and hash against the release lock; v1.0's
fetch() has no such check. Running v1.0's raw fetch against the v1.2 folder would
reintroduce the exact "dataset silently changed" failure mode that common_v12.py was
built to prevent (see its own module docstring, item 2).

VISUAL_* constants are copied unchanged from common.py v0.4.0 (confirmed absent from
common_v12.py by grep - no naming conflict). The backbone/rate decision (5 FPS,
ResNet-18, 512-dim, FP16; locked 2026-09-22, chat) applies to the whole thesis, not
just the v1.0 track, so 132877 must use the same architecture as the other 16 halves.

extract_visual_features_half() takes fps as an explicit argument rather than importing
a local FPS constant, so the caller always passes common_v12.FPS (confirmed 25.0) and
the two tracks can never silently drift apart on frame rate.

INDEXING RULE (2026-09-29, from V12_TRACK_README.md "Checks Part III result", real run
on the 16 already-copied v1.0 halves, 2026-09-24): feature row j corresponds to decoded
video frame 5j, which equals v1.2 frame index 5j (GSR index = video index in v1.2).
Downstream code MUST pair a feature row with a window by this index rule, not by the
`timestamps` array this function returns. `timestamps` is PTS-based (first_pts_sec +
kept_idx / fps) and is kept only as an audit/sanity field, exactly as the 16 already-
validated v1.0-sourced halves' stored timestamps are not to be trusted for alignment.
This applies equally to 132877's two new halves extracted with this module - do not
special-case them onto the timestamp-based rule just because they are freshly computed.

CHANGELOG
  2026-09-30
    - ADDED ffprobe_video() and decoded_frame_pts(), ported verbatim from common.py
      v0.4.0 section 9 ("Probes"). Discovered live, running the 132877 extraction
      notebook, that these two functions were never ported to common_v12.py - an
      incorrect assumption on my part that they existed there, caught by a real
      AssertionError, not by review. They are pure computation (open a video path,
      shell out to ffprobe, return numbers) with no v1.0-specific fetch/manifest
      dependency, so the same "ported here, not on common_v12.py" reasoning already
      used for the three functions below applies equally to them. Driver notebooks
      must call these as N2.ffprobe_video / N2.decoded_frame_pts, not C.ffprobe_video.
"""
from __future__ import annotations

VISUAL_FPS = 5.0
VISUAL_BACKBONE = "resnet18"
VISUAL_DIM = 512
VISUAL_DTYPE = "float16"
VISUAL_INPUT_HEIGHT = 224
VISUAL_IMAGENET_MEAN = (0.485, 0.456, 0.406)
VISUAL_IMAGENET_STD = (0.229, 0.224, 0.225)


def ffprobe_video(video_path) -> dict:
    """Ported verbatim from common.py v0.4.0 (v1.0 track, section 9 'Probes')."""
    import json as _json
    import subprocess
    from fractions import Fraction
    cmd = ["ffprobe", "-v", "error", "-select_streams", "v:0",
           "-show_entries", "stream=width,height,avg_frame_rate,nb_frames,start_time",
           "-show_entries", "format=duration,start_time", "-of", "json", str(video_path)]
    probe = _json.loads(subprocess.run(cmd, capture_output=True, text=True, check=True).stdout)
    s = probe["streams"][0]
    fr = s.get("avg_frame_rate")
    fmt = probe.get("format", {})
    return {"fps": float(Fraction(fr)) if fr not in (None, "", "0/0") else None,
            "width": int(s["width"]), "height": int(s["height"]),
            "nb_frames_metadata": int(s["nb_frames"]) if s.get("nb_frames") not in (None, "", "N/A") else None,
            "duration_sec": float(fmt.get("duration", "nan")),
            "format_start_time": float(fmt.get("start_time", "nan"))}


def decoded_frame_pts(video_path):
    """Ported verbatim from common.py v0.4.0 (v1.0 track, section 9 'Probes')."""
    import subprocess
    import numpy as np
    cmd = ["ffprobe", "-v", "error", "-select_streams", "v:0",
           "-show_entries", "frame=best_effort_timestamp_time", "-of", "csv=p=0", str(video_path)]
    out = subprocess.run(cmd, capture_output=True, text=True, check=True).stdout
    vals = []
    for line in out.splitlines():
        try:
            vals.append(float(line.split(",")[0].strip()))
        except ValueError:
            pass
    return np.array(vals, dtype=float)


def visual_preprocess_frame(frame_bgr, out_height: int = VISUAL_INPUT_HEIGHT):
    import cv2
    import numpy as np
    h, w = frame_bgr.shape[:2]
    scale = out_height / h
    new_w = max(1, int(round(w * scale)))
    resized = cv2.resize(frame_bgr, (new_w, out_height), interpolation=cv2.INTER_AREA)
    rgb = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB).astype(np.float32) / 255.0
    return rgb.transpose(2, 0, 1)


def load_visual_backbone():
    import torch
    if VISUAL_BACKBONE != "resnet18":
        raise RuntimeError(f"No loader wired up for VISUAL_BACKBONE={VISUAL_BACKBONE!r}.")
    from torchvision.models import ResNet18_Weights, resnet18
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = resnet18(weights=ResNet18_Weights.IMAGENET1K_V1)
    model.fc = torch.nn.Identity()
    model.eval().to(device)
    mean = torch.tensor(VISUAL_IMAGENET_MEAN, dtype=torch.float32).view(1, 3, 1, 1).to(device)
    std = torch.tensor(VISUAL_IMAGENET_STD, dtype=torch.float32).view(1, 3, 1, 1).to(device)

    def feature_fn(batch_np):
        with torch.no_grad():
            t = torch.from_numpy(batch_np).to(device)
            t = (t - mean) / std
            out = model(t)
            if out.shape[-1] != VISUAL_DIM:
                raise RuntimeError(f"Backbone output dim {out.shape[-1]} != "
                                   f"VISUAL_DIM {VISUAL_DIM} - architecture drifted.")
            return out.float().cpu().numpy()

    return feature_fn, device


def extract_visual_features_half(video_path, n_native_frames: int, first_pts_sec: float,
                                 feature_fn, fps: float, sample_every: int | None = None,
                                 batch_size: int = 32) -> tuple:
    import cv2
    import numpy as np
    sample_every = sample_every or int(round(fps / VISUAL_FPS))
    cap = cv2.VideoCapture(str(video_path))
    if not cap.isOpened():
        raise RuntimeError(f"Could not open video for decode: {video_path}")
    feats, kept_idx = [], []
    batch_frames, batch_idx = [], []
    idx = 0
    try:
        while idx < n_native_frames:
            ok, frame = cap.read()
            if not ok:
                break
            if idx % sample_every == 0:
                batch_frames.append(visual_preprocess_frame(frame))
                batch_idx.append(idx)
            if len(batch_frames) == batch_size:
                feats.append(feature_fn(np.stack(batch_frames)))
                kept_idx.extend(batch_idx)
                batch_frames, batch_idx = [], []
            idx += 1
        if batch_frames:
            feats.append(feature_fn(np.stack(batch_frames)))
            kept_idx.extend(batch_idx)
    finally:
        cap.release()
    if feats:
        arr = np.concatenate(feats, axis=0).astype(VISUAL_DTYPE)
    else:
        arr = np.zeros((0, VISUAL_DIM), dtype=VISUAL_DTYPE)
    timestamps = first_pts_sec + np.asarray(kept_idx, dtype=np.float64) / fps
    audit = {"n_native_frames_requested": n_native_frames, "n_decoded": idx,
             "n_kept": len(kept_idx), "sample_every": sample_every,
             "feature_shape": list(arr.shape), "feature_dtype": str(arr.dtype)}
    if idx < n_native_frames:
        audit["short_decode"] = (f"decoded {idx} frames, expected at least "
                                 f"{n_native_frames} - the video file has fewer "
                                 "frames than requested.")
    return arr, timestamps, audit
