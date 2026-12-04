"""common_v12.py - shared module for the SoccerTrack v2 release-v1.2 track (N1 v1.2, checks, Gate E/H v1.2).

Lives at:  MyDrive/Thesis_Project_v12/code/common_v12.py
Import in every notebook as:   import common_v12 as C      (never `from common_v12 import *`)

Lineage: derived from common.py v0.4.0 (the v1.0-data track, MyDrive/Thesis_Project, untouched by this
file). This module is a separate track on a separate Drive root so that results from the v1.0 data and
from the v1.2 data can be compared later. Nothing here reads or writes the v1.0 track's folders.

What this module adds over v0.4.0 (each item answers a weakness found on 2026-09-24, when the Drive and
Hugging Face copies of the dataset silently changed from v1.0 to v1.2 under a fixed inventory count):
  1. Release lock. The dataset is pinned to one Hugging Face commit. The lock file stores size and
     sha256 (or git blob id) for every one of the 197 files and is written once, never overwritten.
  2. Verified fetch. A file is accepted only if its size and hash equal the lock, whichever source it
     came from (vault, Hugging Face at the pinned commit, Drive). A failed file is deleted, never kept.
  3. Vault. Every small release file is copied to Drive once, verified, so the exact bytes survive even
     if the upstream repository is rewritten (the v1.0 history was already squashed once).
  4. Lock-stamped checkpoints. A checkpoint row made under a different lock is not counted as done.
  5. Hold registry. Matches 132831 and 132877 are processed but marked unusable until a person records
     a decision (append-only file). Nothing here lifts a hold by itself.
  6. Facts from CHANGES_v1_1.md / CHANGES_v1_2.md are embedded with their source and can be cross-checked
     against the live notes by parse_markdown_tables() and crosscheck_release_notes().
  7. v1.2 conventions: half-local millisecond clock, 1-based frame k = video frame k, image_id =
     "3" + info.id + 6-digit frame, BAS `frame` field, one ball row per GSR frame.

Data-loss rule (unchanged): local files under LOCAL_DATA are scratch copies of re-downloadable data.
Nothing on Drive is ever deleted by this module. Every derived output is written to Drive atomically.

CHANGELOG
  0.5.1 (2026-09-30) - ADDED bas_class_census(bas_df): per-class event counts for
      BAA_10_CLASSES, excluding dup_extra rows. Added after a real mismatch: computing
      per-class counts directly from audit_bas_v12()'s raw stats (which intentionally
      count every row, duplicates included) overcounted DRIVE by 1 on match 128057
      (raw_index 621, an exact-duplicate event) - 6416 vs the correct 6415 on the 8
      matches recorded before 132877's release. audit_bas_v12() itself is unchanged;
      this is a new, separate counting function for downstream class census/weights.
  0.5.0 (2026-09-24) - first version of the v1.2 track. Copies the guards of common.py 0.4.0
      (require_drive, require_runtime, disk pin/release, assert_no_shadowing, hf_login, Checkpoint,
      atomic writes, environment_snapshot, log_event) and replaces the release handling: pinned commit,
      write-once release lock, verified fetch, vault, hold registry, v1.2 loaders and windows.
      Removed relative to 0.4.0: the Gate E alignment table (per-half PTS offset and tail-loss
      classification), because in v1.2 annotation frame k is video frame k in every half; the v1.0
      period-XML parser; the N2 visual extraction helpers (N2 is not part of this notebook set).
      Kept as facts only: the recorded Gate E numbers, used to cross-check the release's video-frame
      column.
"""
from __future__ import annotations

import hashlib
import json
import math
import numbers
import os
import platform
import shutil
import subprocess
import sys
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path

COMMON_VERSION = "0.5.1"
COMMON_TRACK = "release-v1.2"

HF_REPO_ID = "atomscott/soccertrack-v2"
HF_REPO_TYPE = "dataset"
HF_SECRET_NAME = "HF_TOKEN"
HF_ACCESS_PROBE_FILE = "README.md"
PIN_COMMIT_PREFIX = "325bd4c5"
PIN_RELEASE_LABEL = "v1.2"
OLDER_COMMIT_PREFIXES = {"v1.0": "ef8f385c", "v1.1": "5eb2ff29"}
DRIVE_URL = "https://drive.google.com/drive/folders/1N2Qx2qkFgRtpbHitl2Vh6sLVYGgqkWwn"

DRIVE_MOUNT = Path("/content/drive")
V12_ROOT_NAME = "Thesis_Project_v12"
V12_ROOT = DRIVE_MOUNT / "MyDrive" / V12_ROOT_NAME
CODE_DIR = V12_ROOT / "code"
LOCK_DIR = V12_ROOT / "release_lock"
VAULT_DIR = V12_ROOT / "vault"
STATE_DIR = V12_ROOT / "research_state"
SEED_DIR = STATE_DIR / "seed"
DECISION_DIR = STATE_DIR / "decisions"
ARTIFACT_ROOT = V12_ROOT / "artifacts"
N1_DIR = ARTIFACT_ROOT / "n1"
N2_DIR = ARTIFACT_ROOT / "n2"
DIAG_DIR = ARTIFACT_ROOT / "diagnostics"
CK_DIR = N1_DIR / "checkpoints"
WINDOWS_DIR = N1_DIR / "windows"
ARRAYS_DIR = N1_DIR / "gsr_arrays"
AUDIT_DIR = N1_DIR / "bas_audit"
IMPORT_DIR = V12_ROOT / "imports" / "v1_0"
RUN_LOG = ARTIFACT_ROOT / "run_log.jsonl"
MANIFEST_CACHE = ARTIFACT_ROOT / "manifest_cache.json"
LOCK_PATH = LOCK_DIR / "release_lock_v1_2.json"
LOCAL_SHA_PATH = LOCK_DIR / "local_sha256_v1_2.json"
DECISIONS_PATH = DECISION_DIR / "hold_decisions.jsonl"

CONTENT_ROOT = Path("/content")
LOCAL_DATA = Path("/content/soccertrack_v2_v12")
LOCAL_TMP = Path("/content/_baa_v12_tmp")
MIN_FREE_GB = 15.0
VAULT_MAX_BYTES = 50 * 1024 * 1024

HALVES = (1, 2)
HALF_SUFFIX = {1: "1st", 2: "2nd"}
ALL_MATCHES = ("117092", "117093", "118575", "118576", "118577",
               "118578", "128057", "128058", "132831", "132877")
MATCH_INDEX = {m: i for i, m in enumerate(ALL_MATCHES)}
MATCH_LABEL = {m: f"M{i + 1}" for m, i in MATCH_INDEX.items()}

FPS = 25.0
FRAME_MS = 40
OBS_MS = 30_000
ANT_MS = 5_000
STRIDE_MS = 5_000
GRID_FPS = 5.0
VIDEO_BOUND = "observation"
STATE_MAX_MISSING_FRAMES = 0

SOCCERTRACK_12_CLASSES = ["PASS", "DRIVE", "HEADER", "HIGH PASS", "OUT", "CROSS",
                          "THROW IN", "SHOT", "BALL PLAYER BLOCK",
                          "PLAYER SUCCESSFUL TACKLE", "FREE KICK", "GOAL"]
BAA_EXCLUDED_CLASSES = {"FREE KICK", "GOAL"}
BAA_10_CLASSES = [c for c in SOCCERTRACK_12_CLASSES if c not in BAA_EXCLUDED_CLASSES]
BAA_CLASS_TO_INDEX = {c: i for i, c in enumerate(BAA_10_CLASSES)}
TACTICAL_ROLES = {"player", "goalkeeper"}
ROLE_CODE = {"player": 0, "goalkeeper": 1}
TEAM_CODE = {"left": 0, "right": 1}

EXPECTED_LOCK_COMPONENTS = {".gitattributes": 1, "CHANGES_v1_1.md": 1, "CHANGES_v1_2.md": 1,
                            "README.md": 1, "ball": 20, "bas": 10, "gsr": 20, "mot": 21,
                            "raw": 102, "videos": 20}
EXPECTED_LOCK_FILES = 197

CANARY_BAS_PATH = "bas/117093/117093_12_class_events.json"
CANARY_BAS_SHA256 = "3af71f3c1c30184a3deddb9485299dc2d4e6faa8c629e5966ca500e7eddf768f"
CANARY_BAS_BYTES = 479053
PILOT_V10_BAS_SHA256 = "0ec47b4467655fc4abcfd5e2debf38440905da08a28b23758308aa673056765e"
PILOT_V10_BAS_BYTES = 417105
RELEASE_FACTS_SOURCE = ("CHANGES_v1_1.md and CHANGES_v1_2.md of atomscott/soccertrack-v2 (release v1.1 and "
                        "v1.2 notes), read and transcribed 2026-09-24; cross-checkable with "
                        "crosscheck_release_notes()")

RELEASE_HALF_FACTS = {
    ("117092", 1): (67375, 0, 0, 67375, 67375, "3840x1906"),
    ("117092", 2): (67576, 27, 0, 67549, 67550, "3840x1906"),
    ("117093", 1): (67650, 25, 0, 67625, 67625, "4096x1080"),
    ("117093", 2): (70475, 0, 0, 70475, 70475, "4096x1080"),
    ("118575", 1): (72101, 2, 249, 71850, 71850, "4096x1080"),
    ("118575", 2): (73676, 1, 250, 73425, 73425, "4096x1080"),
    ("118576", 1): (73101, 27, 249, 72825, 72825, "4096x1080"),
    ("118576", 2): (73051, 29, 247, 72775, 72775, "4096x1080"),
    ("118577", 1): (72676, 0, 251, 72425, 72425, "4096x1080"),
    ("118577", 2): (72751, 24, 252, 72475, 72475, "4096x1080"),
    ("118578", 1): (70626, 26, 250, 70350, 70350, "4096x1080"),
    ("118578", 2): (71225, 1, 249, 70975, 70975, "4096x1080"),
    ("128057", 1): (67650, 25, 0, 67625, 67625, "4096x1080"),
    ("128057", 2): (70375, 25, 0, 70350, 70350, "4096x1080"),
    ("128058", 1): (69251, 26, 250, 68975, 68975, "4096x1080"),
    ("128058", 2): (68025, 24, 251, 67750, 67750, "4096x1080"),
    ("132831", 1): (67800, 1, 24, 67775, 67775, "3840x1504"),
    ("132831", 2): (68401, 5, 21, 68375, 68375, "3840x1504"),
    ("132877", 1): (67713, 16, 0, 67697, 67700, "4096x1084"),
    ("132877", 2): (69376, 30, 0, 69346, 69350, "4096x1084"),
}
HALF_FACT_FIELDS = ("v10_annotated", "dropped_before", "dropped_after", "v11_frames",
                    "video_frames", "video_size")
HALF_FACT_TOTALS = {"v10_annotated": 1_400_874, "dropped_before": 314, "dropped_after": 2_543,
                    "v11_frames": 1_398_017, "video_frames": 1_398_025}

V12_COUNTS = {
    "117092": (67375, 67549, 2_967_010, 2085),
    "117093": (67625, 70475, 3_038_090, 2252),
    "118575": (71850, 73425, 3_187_495, 2117),
    "118576": (72825, 72775, 3_200_207, 2129),
    "118577": (72425, 72475, 3_182_525, 1945),
    "118578": (70350, 70975, 3_109_075, 2106),
    "128057": (67625, 70350, 3_035_450, 1932),
    "128058": (68975, 67750, 3_008_271, 2144),
    "132831": (67775, 68375, 2_994_702, 2440),
    "132877": (67700, 69350, 3_014_445, 2278),
}
V12_COUNT_TOTALS = {"frames_h1": 694_525, "frames_h2": 703_499, "objects": 30_737_270, "events": 21_428}
V12_GSR_FRAMES = {(m, 1): v[0] for m, v in V12_COUNTS.items()}
V12_GSR_FRAMES.update({(m, 2): v[1] for m, v in V12_COUNTS.items()})
V12_OBJECTS = {m: v[2] for m, v in V12_COUNTS.items()}
V12_EVENTS = {m: v[3] for m, v in V12_COUNTS.items()}

V11_EVENT_TABLE = {
    "117092": (3142, 1056, 0, 1, 2085),
    "117093": (2252, 0, 0, 0, 2252),
    "118575": (2117, 0, 0, 0, 2117),
    "118576": (2131, 0, 0, 2, 2129),
    "118577": (1946, 0, 0, 1, 1945),
    "118578": (2106, 0, 0, 0, 2106),
    "128057": (1932, 0, 0, 0, 1932),
    "128058": (2144, 0, 0, 0, 2144),
    "132831": (3162, 719, 3, 0, 2440),
    "132877": (2731, 451, 2, 3, 2275),
}
V11_EVENT_FIELDS = ("v10_events", "third_period_removed", "outside_annotated_removed",
                    "before_video_start_removed", "v11_events")
V11_EVENT_TOTALS = {"v10_events": 23_663, "third_period_removed": 2_226,
                    "outside_annotated_removed": 5, "before_video_start_removed": 7, "v11_events": 21_425}

PLACEHOLDER_REMOVED_V12 = {("117092", 1): 25, ("118578", 2): 8, ("128058", 2): 10, ("132831", 1): 22,
                           ("132831", 2): 238, ("132877", 1): 44, ("132877", 2): 371}
PLACEHOLDER_REMOVED_TOTAL = 718
WHOLE_PLACEHOLDER_FRAMES_V12 = 9
KNOWN_DUPLICATE_EXTRA = {"128057": 1, "132831": 3, "132877": 1}
HALFWAY_EVENTS = {"total": 392, "later_frame": 205, "earlier_frame": 187}
BALL_FILLED_V11 = {("117092", 1): 1, ("132831", 1): 1, ("132831", 2): 4, ("132877", 1): 25, ("132877", 2): 25}
BALL_NAN_STABLE_V12 = {("117092", 1): 1, ("132831", 1): 1, ("132831", 2): 4}
M10_LEADING_UNLABELED_H1 = 10
M10_MATCH = "132877"
MP4_START_1S_HALVES = frozenset({
    ("117092", 2), ("117093", 1), ("118576", 1), ("118576", 2), ("118577", 2), ("118578", 1),
    ("128057", 1), ("128057", 2), ("128058", 1), ("128058", 2), ("132831", 1), ("132831", 2),
    ("132877", 1), ("132877", 2)})
SYNC_RESIDUAL_FRAMES = {("118576", 2): 3, ("132831", 2): 3, ("118577", 2): 2, ("128058", 2): 2}
SYNC_NOT_MEASURABLE = ("117092",)
SPLIT = {"test": ("128057", "132831"), "validation": ("117093", "132877"),
         "train": ("117092", "118575", "118576", "118577", "118578", "128058")}
PREDICTED_WINDOWS_117093 = {1: 534, 2: 557, "total": 1091, "v10_total": 1092}
V10_TRACK_RECORDED = {"windows_total": 8917, "windows_usable": 8897, "usable_halves": 16, "matches": 8,
                      "source": "N1 run of the v1.0 track (8 non-quarantined matches), recorded in the project "
                                "notes on 2026-09-22/23"}

GATE_E_V10_RECORDED = [
    ("117092", 1, 0, 0.0), ("117092", 2, -26, 1.0),
    ("117093", 1, -25, 1.0), ("117093", 2, 0, 0.0),
    ("118575", 1, -251, 0.0), ("118575", 2, -251, 0.0),
    ("118576", 1, -276, 1.0), ("118576", 2, -276, 1.0),
    ("118577", 1, -251, 0.0), ("118577", 2, -276, 1.0),
    ("118578", 1, -276, 1.0), ("118578", 2, -250, 0.0),
    ("128057", 1, -25, 1.0), ("128057", 2, -25, 1.0),
    ("128058", 1, -276, 1.0), ("128058", 2, -275, 1.0),
    ("132877", 1, -13, 1.0), ("132877", 2, -26, 1.0),
    ("132831", 1, -25, 1.0), ("132831", 2, -26, 1.0),
]
GATE_E_V10_SOURCE = ("Gate E sweep final table (frame_count_diff = decoded video frames - v1.0 GSR images; "
                     "first_pts in seconds), transcribed in common.py 0.4.0 from the Gate E chat 2026-09-17/19")

HOLD_DEFAULTS = {
    "132831": ("HOLD_PENDING_REVIEW: v1.2 regenerated the calibration files in raw/ (keypoints, camera "
               "intrinsics, maps, homography; fisheye RMS 1,260.95 px before, 18.07 px now), but the v1.2 "
               "notes state that no pitch position was edited, so it is not established whether the shipped "
               "GSR pitch coordinates depended on the defective calibration. Quarantined under the v1.0 "
               "track. Lift only by an explicit recorded decision."),
    "132877": ("HOLD_PENDING_REVIEW: v1.2 re-synchronised this match (pitch positions, ball arrays, events) "
               "and regenerated bbox_image from pitch positions. The raw tracker XML still has no <period> "
               "elements, which is not needed under the per-half video clock. Quarantined under the v1.0 "
               "track. Lift only by an explicit recorded decision."),
}
DECISION_CHOICES = ("RELEASE_TO_USABLE", "KEEP_HOLD", "EXCLUDE")


def _file_sha256(path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()


sha256_file = _file_sha256
COMMON_SHA256 = _file_sha256(Path(__file__))


def hash_file(path, want_git_sha1: bool = False) -> dict:
    """One pass over a file: size, sha256 and (optionally) the git blob sha1 that the Hugging Face tree
    reports as blob_id for files that are not stored with LFS."""
    path = Path(path)
    size = path.stat().st_size
    h256 = hashlib.sha256()
    h1 = hashlib.sha1(b"blob %d\0" % size) if want_git_sha1 else None
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 22), b""):
            h256.update(chunk)
            if h1 is not None:
                h1.update(chunk)
    return {"size": size, "sha256": h256.hexdigest(), "git_sha1": h1.hexdigest() if h1 else None}


def now_utc() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def print_banner() -> None:
    lock = f" lock={lock_sha12()}" if _LOCK is not None else " lock=<not loaded>"
    print(f"common_v12.py v{COMMON_VERSION} ({COMMON_TRACK}) sha256={COMMON_SHA256[:12]}{lock} "
          f"loaded from {__file__}")


_LOCK = None


def lock_sha12() -> str:
    if _LOCK is None:
        raise RuntimeError("Release lock not loaded. Run C.create_or_load_lock() first.")
    return _LOCK["lock_sha256"][:12]


def environment_snapshot() -> dict:
    import importlib.metadata as md
    pkgs = {}
    for name in ("numpy", "pandas", "pyarrow", "gdown", "ijson", "huggingface_hub", "psutil",
                 "torch", "torchvision"):
        try:
            pkgs[name] = md.version(name)
        except md.PackageNotFoundError:
            pkgs[name] = None
    try:
        import ijson
        backend = getattr(ijson, "backend", None)
    except ImportError:
        backend = None
    return {"python": sys.version.split()[0], "platform": platform.platform(), "packages": pkgs,
            "ijson_backend": backend, "common_version": COMMON_VERSION, "common_track": COMMON_TRACK,
            "common_sha256": COMMON_SHA256,
            "lock_sha256": _LOCK["lock_sha256"] if _LOCK is not None else None}


def require_drive() -> None:
    """Refuse to write anything unless Google Drive is really mounted."""
    if not (os.path.ismount(str(DRIVE_MOUNT)) and (DRIVE_MOUNT / "MyDrive").is_dir()):
        raise RuntimeError("Google Drive is not mounted at /content/drive. Run "
                           "drive.mount('/content/drive') first - refusing to write state to the "
                           "ephemeral local disk.")


def ensure_dirs() -> None:
    require_drive()
    for d in (V12_ROOT, CODE_DIR, LOCK_DIR, VAULT_DIR, STATE_DIR, SEED_DIR, DECISION_DIR, ARTIFACT_ROOT,
              N1_DIR, N2_DIR, DIAG_DIR, CK_DIR, WINDOWS_DIR, ARRAYS_DIR, AUDIT_DIR, IMPORT_DIR):
        d.mkdir(parents=True, exist_ok=True)
    for d in (LOCAL_DATA, LOCAL_TMP):
        d.mkdir(parents=True, exist_ok=True)


def log_event(stage: str, event: str, **fields) -> None:
    """Append one line to the Drive run log. Every entry carries the module hash and, once loaded, the
    release lock hash, so any output can be traced to the exact code and data that produced it."""
    require_drive()
    RUN_LOG.parent.mkdir(parents=True, exist_ok=True)
    rec = {"ts": now_utc(), "stage": stage, "event": event, "common_version": COMMON_VERSION,
           "common_sha256": COMMON_SHA256,
           "lock_sha256": _LOCK["lock_sha256"] if _LOCK is not None else None, **fields}
    with RUN_LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps(rec, default=str) + "\n")


def has_gpu() -> bool:
    if shutil.which("nvidia-smi") is None:
        return False
    r = subprocess.run(["nvidia-smi", "-L"], capture_output=True, text=True)
    return r.returncode == 0 and "GPU" in r.stdout


def require_runtime(kind: str) -> None:
    """kind='cpu' or 'gpu'. Raises instead of warning: a wrong runtime burns compute units."""
    gpu = has_gpu()
    if kind == "cpu" and gpu:
        raise RuntimeError("GPU runtime attached to a CPU-only notebook. Switch to CPU "
                           "(Runtime > Change runtime type) - this stage costs 0 units on CPU.")
    if kind == "gpu" and not gpu:
        raise RuntimeError("This notebook needs a GPU runtime and none is attached.")
    print(f"Runtime OK: {'GPU' if gpu else 'CPU'} (required: {kind.upper()})")


def assert_no_shadowing(namespace: dict) -> None:
    """Raise if the notebook defines a function with the same name as one in this module, or holds a
    stale copy from before an importlib.reload."""
    me = sys.modules[__name__]
    clashes = [n for n in _PUBLIC_FUNCTIONS
               if n in namespace and namespace[n] is not getattr(me, n)]
    if clashes:
        raise RuntimeError(f"Notebook shadows common_v12 functions: {clashes}. Delete the local "
                           "definitions and call them as C.<name> instead.")
    print("Shadowing check OK: no local copies of common_v12 functions.")


def _hf_paths():
    try:
        from huggingface_hub import constants
        return Path(constants.HF_TOKEN_PATH), Path(constants.HF_HUB_CACHE)
    except Exception:
        home = Path(os.environ.get("HF_HOME", Path.home() / ".cache" / "huggingface"))
        return home / "token", home / "hub"


def hf_login(interactive_fallback: bool = True):
    """Log in from the Colab secret HF_TOKEN, else the interactive prompt. Prints the account name only."""
    from huggingface_hub import login, whoami
    token = None
    try:
        from google.colab import userdata
        token = userdata.get(HF_SECRET_NAME)
    except Exception as exc:
        print(f"Colab secret '{HF_SECRET_NAME}' not readable ({type(exc).__name__}).")
    if token:
        login(token=token, add_to_git_credential=False)
    elif interactive_fallback:
        login()
    else:
        return None
    user = whoami().get("name")
    print(f"Hugging Face login OK as: {user}")
    return user


def ensure_hf_login() -> None:
    from huggingface_hub import get_token
    if get_token() is None:
        print("HF token missing - logging in again.")
        hf_login()


def hf_check_access(revision: str | None = None) -> bool:
    """True only if the account can read repository metadata AND download a file at `revision`.
    Metadata visibility alone is not enough (gated datasets can show metadata and refuse files)."""
    from huggingface_hub import HfApi, get_hf_file_metadata, hf_hub_url
    try:
        HfApi().dataset_info(HF_REPO_ID, revision=revision)
    except Exception as exc:
        print(f"HF access FAILED ({type(exc).__name__}): repository metadata not visible. Open "
              f"https://huggingface.co/datasets/{HF_REPO_ID} while logged in and accept the terms. "
              "The vault and Drive fallbacks still work for files already stored.")
        return False
    try:
        url = hf_hub_url(HF_REPO_ID, HF_ACCESS_PROBE_FILE, repo_type=HF_REPO_TYPE, revision=revision)
        get_hf_file_metadata(url)
    except Exception as exc:
        print(f"HF access FAILED AT FILE LEVEL ({type(exc).__name__}): metadata is visible but a file "
              f"request for {HF_ACCESS_PROBE_FILE} was refused. Check the access-request status on "
              f"https://huggingface.co/datasets/{HF_REPO_ID}.")
        return False
    print(f"HF access OK: {HF_REPO_ID} @ {revision or 'main'} (file-level access confirmed via "
          f"{HF_ACCESS_PROBE_FILE})")
    return True


_PINNED: set = set()


def pin(*paths) -> None:
    for p in paths:
        _PINNED.add(Path(p).resolve())


def pinned() -> list:
    return sorted(str(p) for p in _PINNED)


def disk_free_gb(path=None) -> float:
    return shutil.disk_usage(str(path or CONTENT_ROOT)).free / 1e9


def _tree_bytes(path: Path) -> int:
    if not path.exists():
        return 0
    if path.is_file():
        return path.stat().st_size
    return sum(p.stat().st_size for p in path.rglob("*") if p.is_file())


def disk_report() -> dict:
    total, used, free = shutil.disk_usage(str(CONTENT_ROOT))
    rep = {"total_gb": round(total / 1e9, 1), "free_gb": round(free / 1e9, 1),
           "scratch_gb": round(_tree_bytes(LOCAL_DATA) / 1e9, 2), "pinned_files": len(_PINNED)}
    print(f"Disk: {rep['free_gb']} GB free of {rep['total_gb']} GB | scratch data: "
          f"{rep['scratch_gb']} GB | pinned: {rep['pinned_files']}")
    return rep


def _rm(path: Path) -> int:
    path = Path(path)
    if not path.exists():
        return 0
    size = _tree_bytes(path)
    if path.is_dir():
        shutil.rmtree(path, ignore_errors=True)
    else:
        path.unlink(missing_ok=True)
    return size


def _assert_scratch(path: Path) -> None:
    rp = Path(path).resolve()
    if not any(rp == r or r in rp.parents for r in (LOCAL_DATA.resolve(), LOCAL_TMP.resolve())):
        raise RuntimeError(f"Refusing to delete outside local scratch: {rp}")


def safe_cleanup() -> float:
    """Free local disk: unpinned scratch files, the HF blob cache and pip's cache. Never touches Drive,
    a pinned file, or the HF token file."""
    token_path, hub_cache = _hf_paths()
    had_token = token_path.exists()
    freed = 0
    for root in (LOCAL_DATA, LOCAL_TMP):
        if not root.exists():
            continue
        for p in sorted(root.rglob("*"), key=lambda x: len(x.parts), reverse=True):
            if p.is_file() and p.resolve() not in _PINNED:
                freed += _rm(p)
    freed += _rm(hub_cache)
    freed += _rm(Path.home() / ".cache" / "pip")
    if had_token and not token_path.exists():
        raise RuntimeError("HF token file disappeared during cleanup - stop and investigate.")
    print(f"Cleanup freed {freed / 1e9:.2f} GB; free now {disk_free_gb():.1f} GB "
          f"({len(_PINNED)} pinned files kept)")
    return freed / 1e9


def ensure_free_space(min_gb: float = MIN_FREE_GB) -> None:
    if disk_free_gb() >= min_gb:
        return
    print(f"Free space below {min_gb} GB - running safe cleanup.")
    safe_cleanup()
    if disk_free_gb() < min_gb:
        raise RuntimeError(f"Still under {min_gb} GB free after cleanup (pinned: {pinned()}). "
                           "Stop and check what is occupying /content.")


def release(*paths) -> float:
    """Delete local raw files of a unit and unpin them. Call in `finally:`."""
    freed = 0
    for p in paths:
        p = Path(p)
        _assert_scratch(p)
        _PINNED.discard(p.resolve())
        freed += _rm(p)
    return freed / 1e9


def release_after_persist(local_paths, proof_paths) -> None:
    """Refuse to delete raws unless every derived output exists on Drive and is non-empty."""
    missing = [str(p) for p in proof_paths if not (Path(p).exists() and Path(p).stat().st_size > 0)]
    if missing:
        raise RuntimeError(f"Refusing to delete raw data: outputs not persisted: {missing}")
    gb = release(*local_paths)
    print(f"Released {gb:.2f} GB of raw scratch data (outputs verified on Drive).")


def _atomic_write_bytes(dest, writer) -> Path:
    """writer(tmp_path) produces the file; it is then moved into place and its size verified."""
    require_drive()
    dest = Path(dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_name(f"{dest.name}.tmp-{os.getpid()}-{uuid.uuid4().hex[:8]}")
    try:
        writer(tmp)
    except BaseException:
        tmp.unlink(missing_ok=True)
        raise
    size = tmp.stat().st_size
    if size == 0:
        tmp.unlink(missing_ok=True)
        raise RuntimeError(f"Refusing to write an empty file: {dest}")
    os.replace(tmp, dest)
    if not dest.exists() or dest.stat().st_size != size:
        raise RuntimeError(f"Write verification failed for {dest}")
    return dest


def copy_atomic(src, dest) -> Path:
    def w(tmp):
        shutil.copyfile(src, tmp)
    return _atomic_write_bytes(dest, w)


def save_json(obj, dest) -> Path:
    def w(tmp):
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(obj, f, indent=2, default=str)
    return _atomic_write_bytes(dest, w)


def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_table(df, dest_stem) -> tuple:
    """Parquet (for code) and CSV (for eyes), both atomic. If pyarrow is missing, CSV only and a notice."""
    dest_stem = Path(dest_stem)
    csv = _atomic_write_bytes(dest_stem.with_suffix(".csv"), lambda tmp: df.to_csv(tmp, index=False))
    try:
        pq = _atomic_write_bytes(dest_stem.with_suffix(".parquet"),
                                 lambda tmp: df.to_parquet(tmp, index=False))
    except ImportError:
        print("pyarrow not available: wrote CSV only for", dest_stem.name)
        pq = None
    return pq, csv


def load_table(dest_stem):
    import pandas as pd
    dest_stem = Path(dest_stem)
    pq, csv = dest_stem.with_suffix(".parquet"), dest_stem.with_suffix(".csv")
    if pq.exists():
        return pd.read_parquet(pq)
    if csv.exists():
        return pd.read_csv(csv, dtype={"match_id": str})
    raise FileNotFoundError(f"No table at {dest_stem} (.parquet or .csv)")


def save_npz(dest, **arrays) -> Path:
    """Compressed npz staged on local disk first (np.savez appends .npz to names)."""
    import numpy as np
    LOCAL_TMP.mkdir(parents=True, exist_ok=True)
    local = LOCAL_TMP / (Path(dest).stem + ".npz")
    np.savez_compressed(local, **arrays)
    out = copy_atomic(local, dest)
    local.unlink(missing_ok=True)
    return out


class Checkpoint:
    """JSON list of row dicts on Drive, one row per work unit, bound to the release lock.

    Rules (each one a bug that occurred earlier in this project):
      1. record() after EVERY unit, never only at the end.
      2. done() re-reads the file on every call, so no in-memory skip-set goes stale.
      3. Only status == "OK" counts as done; ERROR rows retry on the next pass.
      4. Raw inputs are released in `finally:`, not on the success path only.
      5. A row written under a different release lock is NOT counted as done (it describes other data).
    record() writes atomically. Duplicate rows for a key collapse to the best one (latest OK, else latest).
    """

    def __init__(self, path, key_fields=("match_id", "half"), lock_bound: bool = True):
        self.path = Path(path)
        self.key_fields = tuple(key_fields)
        self.lock_bound = lock_bound
        self.stale_rows = 0
        self._warned = False

    def key(self, row: dict) -> tuple:
        return tuple(str(row[k]) for k in self.key_fields)

    def _read_raw(self) -> list:
        if not self.path.exists():
            return []
        with self.path.open("r", encoding="utf-8") as f:
            return json.load(f)

    def _current_rows(self) -> list:
        raw = self._read_raw()
        if not self.lock_bound:
            self.stale_rows = 0
            return raw
        stamp = lock_sha12()
        keep = [r for r in raw if r.get("lock_sha12") == stamp]
        self.stale_rows = len(raw) - len(keep)
        return keep

    def rows(self) -> list:
        best = {}
        for r in self._current_rows():
            k = self.key(r)
            cur = best.get(k)
            if cur is None or r.get("status") == "OK" or cur.get("status") != "OK":
                best[k] = r
        if self.stale_rows and not self._warned:
            self._warned = True
            print(f"WARNING: {self.path.name}: {self.stale_rows} row(s) were written under a different "
                  "release lock and are ignored (they describe different data).")
        return list(best.values())

    def done(self) -> set:
        return {self.key(r) for r in self.rows() if r.get("status") == "OK"}

    def is_done(self, **key_values) -> bool:
        return tuple(str(key_values[k]) for k in self.key_fields) in self.done()

    def get(self, **key_values):
        want = tuple(str(key_values[k]) for k in self.key_fields)
        for r in self.rows():
            if self.key(r) == want and r.get("status") == "OK":
                return r
        return None

    def record(self, row: dict) -> None:
        row = {**row, "recorded_at": now_utc(), "common_sha12": COMMON_SHA256[:12]}
        if self.lock_bound:
            row["lock_sha12"] = lock_sha12()
        save_json(self._read_raw() + [row], self.path)

    def summary(self) -> dict:
        out = {}
        for r in self.rows():
            s = r.get("status", "UNKNOWN")
            out[s] = out.get(s, 0) + 1
        return out


def _get(obj, name, default=None):
    if obj is None:
        return default
    if isinstance(obj, dict):
        return obj.get(name, default)
    return getattr(obj, name, default)


def component_of(path: str) -> str:
    return path.split("/")[0] if "/" in path else path


def expected_release_paths() -> dict:
    """Paths the analysis needs, by kind, derived from the naming scheme in the v1.2 notes."""
    out = {"gsr": [], "bas": [], "ball": [], "videos": []}
    for m in ALL_MATCHES:
        out["bas"].append(f"bas/{m}/{m}_12_class_events.json")
        for h in HALVES:
            out["gsr"].append(f"gsr/{m}/{m}_{HALF_SUFFIX[h]}.json")
            out["ball"].append(f"ball/{m}_{HALF_SUFFIX[h]}_ball.npz")
            out["videos"].append(f"videos/{m}/{m}_panorama_{HALF_SUFFIX[h]}_half.mp4")
    return out


def _lock_hash(files: dict) -> str:
    lines = []
    for p in sorted(files):
        e = files[p]
        ident = e.get("sha256") or ("git:" + str(e.get("blob_id")))
        lines.append(f"{p}\t{e['size']}\t{ident}")
    return hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()


def resolve_pin() -> dict:
    """Resolve PIN_COMMIT_PREFIX to the full commit sha through the Hub's commit list. The commit that the
    tag named in the README points to is recorded for information only (unverified mapping)."""
    from huggingface_hub import HfApi
    api = HfApi()
    commits = list(api.list_repo_commits(HF_REPO_ID, repo_type=HF_REPO_TYPE))
    ids = [str(_get(c, "commit_id")) for c in commits]
    hits = [c for c in commits if str(_get(c, "commit_id")).startswith(PIN_COMMIT_PREFIX)]
    if len(hits) != 1:
        raise RuntimeError(f"Expected exactly one commit starting with {PIN_COMMIT_PREFIX}, found "
                           f"{len(hits)} among {len(ids)} commits. If the repository history was rewritten, "
                           "do not create a new lock: use the existing lock file and the vault, and stop "
                           "to ask.")
    tag_target = None
    try:
        refs = api.list_repo_refs(HF_REPO_ID, repo_type=HF_REPO_TYPE)
        for t in _get(refs, "tags", []) or []:
            if _get(t, "name") == PIN_RELEASE_LABEL:
                tag_target = str(_get(t, "target_commit"))
    except Exception as exc:
        tag_target = f"unreadable ({type(exc).__name__})"
    hit = hits[0]
    return {"commit": str(_get(hit, "commit_id")), "commit_created_at": str(_get(hit, "created_at")),
            "commit_title": str(_get(hit, "title")), "head": ids[0], "n_commits": len(ids),
            "tag_target": tag_target}


def tree_at(commit: str) -> dict:
    """{path: {size, sha256, blob_id}} for every file of the repository at `commit`."""
    from huggingface_hub import HfApi
    files = {}
    for e in HfApi().list_repo_tree(HF_REPO_ID, repo_type=HF_REPO_TYPE, revision=commit, recursive=True):
        size = _get(e, "size")
        if size is None:
            continue
        lfs = _get(e, "lfs")
        files[str(_get(e, "path"))] = {"size": int(size), "sha256": _get(lfs, "sha256") if lfs else None,
                                       "blob_id": _get(e, "blob_id")}
    return files


def validate_lock(lock: dict) -> list:
    """Structural checks of a lock dict. Returns a list of problems (empty = fine)."""
    problems = []
    files = lock.get("files") or {}
    if lock.get("schema") != "baa-release-lock/1":
        problems.append(f"unknown lock schema {lock.get('schema')!r}")
    if not str(lock.get("commit", "")).startswith(PIN_COMMIT_PREFIX):
        problems.append(f"lock commit {lock.get('commit')} does not start with {PIN_COMMIT_PREFIX}")
    if len(files) != EXPECTED_LOCK_FILES:
        problems.append(f"lock holds {len(files)} files, expected {EXPECTED_LOCK_FILES}")
    comps = {}
    for p in files:
        comps[component_of(p)] = comps.get(component_of(p), 0) + 1
    if comps != EXPECTED_LOCK_COMPONENTS:
        problems.append(f"component counts {comps} differ from expected {EXPECTED_LOCK_COMPONENTS}")
    for p, e in files.items():
        if not e.get("sha256") and not e.get("blob_id"):
            problems.append(f"{p}: no sha256 and no blob_id")
        if not isinstance(e.get("size"), int) or e["size"] < 0:
            problems.append(f"{p}: bad size {e.get('size')!r}")
    for kind, paths in expected_release_paths().items():
        missing = [p for p in paths if p not in files]
        if missing:
            problems.append(f"{kind}: {len(missing)} expected path(s) missing, e.g. {missing[:2]}")
    recomputed = _lock_hash(files) if files else None
    if lock.get("lock_sha256") != recomputed:
        problems.append("lock_sha256 does not match the file table (the lock file was edited or damaged)")
    problems += check_canary(lock)
    return problems


def check_canary(lock: dict) -> list:
    """The v1.2 BAS of match 117093 is the canary: v1.0 had a different hash and size."""
    problems = []
    if CANARY_BAS_SHA256 == PILOT_V10_BAS_SHA256:
        problems.append("internal: canary hash equals the v1.0 pilot hash")
    e = (lock.get("files") or {}).get(CANARY_BAS_PATH)
    if e is None:
        return problems + [f"canary path {CANARY_BAS_PATH} not in lock"]
    if e["size"] != CANARY_BAS_BYTES:
        problems.append(f"canary size {e['size']} != {CANARY_BAS_BYTES}")
    if e.get("sha256") and e["sha256"] != CANARY_BAS_SHA256:
        problems.append(f"canary sha256 {e['sha256']} != {CANARY_BAS_SHA256}")
    if e["size"] == PILOT_V10_BAS_BYTES or e.get("sha256") == PILOT_V10_BAS_SHA256:
        problems.append("canary matches the v1.0 pilot file: this is not release v1.2")
    return problems


def load_lock(path=None, expected_lock_sha256: str | None = None) -> dict:
    """Read the lock file, validate it, and make it the active lock for this runtime."""
    global _LOCK
    path = Path(path or LOCK_PATH)
    if not path.exists():
        raise RuntimeError(f"No release lock at {path}. Run C.create_or_load_lock() first.")
    lock = load_json(path)
    problems = validate_lock(lock)
    if expected_lock_sha256 and lock.get("lock_sha256") != expected_lock_sha256:
        problems.append(f"lock_sha256 {lock.get('lock_sha256')} != expected {expected_lock_sha256}")
    if problems:
        raise RuntimeError("Release lock failed validation - stop and review:\n  " + "\n  ".join(problems))
    _LOCK = lock
    return lock


def create_or_load_lock(expected_lock_sha256: str | None = None) -> dict:
    """Load the lock if it exists. Otherwise build it once from the Hub at the pinned commit, validate it,
    and write it. An existing lock is never overwritten."""
    require_drive()
    LOCK_DIR.mkdir(parents=True, exist_ok=True)
    if LOCK_PATH.exists():
        lock = load_lock(expected_lock_sha256=expected_lock_sha256)
        print(f"Release lock loaded (existing, not modified): commit {lock['commit'][:8]}, "
              f"{len(lock['files'])} files, lock_sha256 {lock['lock_sha256']}")
        return lock
    pin_info = resolve_pin()
    files = tree_at(pin_info["commit"])
    lock = {"schema": "baa-release-lock/1", "repo_id": HF_REPO_ID, "repo_type": HF_REPO_TYPE,
            "release_label": PIN_RELEASE_LABEL, "pin_prefix": PIN_COMMIT_PREFIX, **pin_info,
            "created_at": now_utc(), "created_by_common": {"version": COMMON_VERSION,
                                                           "sha256": COMMON_SHA256},
            "n_files": len(files), "components": {}, "files": files}
    for p in files:
        lock["components"][component_of(p)] = lock["components"].get(component_of(p), 0) + 1
    lock["lock_sha256"] = _lock_hash(files)
    problems = validate_lock(lock)
    if expected_lock_sha256 and lock["lock_sha256"] != expected_lock_sha256:
        problems.append(f"lock_sha256 {lock['lock_sha256']} != expected {expected_lock_sha256}")
    if problems:
        raise RuntimeError("Refusing to write a release lock that fails validation:\n  " +
                           "\n  ".join(problems))
    save_json(lock, LOCK_PATH)
    lock = load_lock()
    log_event("lock", "created", commit=lock["commit"], n_files=len(lock["files"]))
    print(f"Release lock CREATED: commit {lock['commit']}, {len(lock['files'])} files, "
          f"lock_sha256 {lock['lock_sha256']}")
    if pin_info["tag_target"] and not str(pin_info["tag_target"]).startswith(PIN_COMMIT_PREFIX):
        print(f"NOTE: the Hub tag {PIN_RELEASE_LABEL} points to {pin_info['tag_target']}, not to the pinned "
              f"commit {pin_info['commit'][:8]}. The lock follows the commit prefix. Decide whether that "
              "matters before trusting downstream results.")
    return lock


def install_lock_file(src_path) -> dict:
    """Fallback when the Hub cannot be reached: place a lock file made by an earlier run of this track (for
    example one uploaded through the Colab file dialog). It is validated exactly like a freshly built lock, and
    a different lock that already exists is never replaced."""
    require_drive()
    src = Path(src_path)
    lock = load_json(src)
    problems = validate_lock(lock)
    if problems:
        raise RuntimeError("The supplied lock file failed validation:\n  " + "\n  ".join(problems))
    LOCK_DIR.mkdir(parents=True, exist_ok=True)
    if LOCK_PATH.exists():
        if load_json(LOCK_PATH).get("lock_sha256") != lock["lock_sha256"]:
            raise RuntimeError(f"A different release lock already exists at {LOCK_PATH}. Stop and compare them.")
        return load_lock()
    copy_atomic(src, LOCK_PATH)
    lock = load_lock()
    log_event("lock", "installed_from_file", commit=lock["commit"], n_files=len(lock["files"]))
    print(f"Release lock INSTALLED from {src.name}: commit {lock['commit'][:8]}, lock_sha256 {lock['lock_sha256']}")
    return lock


def verify_lock_against_hub(lock: dict | None = None) -> dict:
    """Detect drift. Compares the Hub tree at the pinned commit with the lock, and reports whether the
    repository head has moved on. A missing commit means history was rewritten: use the vault."""
    lock = lock or _require_lock()
    res = {"resolvable": False, "problems": [], "head": None, "head_is_pinned": None,
           "newer_commits": [], "error": None}
    try:
        live = tree_at(lock["commit"])
        res["resolvable"] = True
    except Exception as exc:
        res["error"] = f"{type(exc).__name__}: {exc}"
        res["problems"].append("pinned commit is not readable on the Hub now (history rewritten, access "
                               "lost, or offline) - the vault and Drive copies are the only sources left")
        return res
    locked = lock["files"]
    if set(live) != set(locked):
        res["problems"].append(f"file set differs: only on Hub {sorted(set(live) - set(locked))[:5]}, "
                               f"only in lock {sorted(set(locked) - set(live))[:5]}")
    for p in sorted(set(live) & set(locked)):
        a, b = live[p], locked[p]
        if a["size"] != b["size"] or (a.get("sha256") or a.get("blob_id")) != (b.get("sha256") or b.get("blob_id")):
            res["problems"].append(f"{p}: content identity differs from the lock")
    try:
        from huggingface_hub import HfApi
        commits = [str(_get(c, "commit_id")) for c in HfApi().list_repo_commits(HF_REPO_ID, repo_type=HF_REPO_TYPE)]
        res["head"] = commits[0]
        res["head_is_pinned"] = commits[0] == lock["commit"]
        if lock["commit"] in commits:
            res["newer_commits"] = commits[:commits.index(lock["commit"])]
    except Exception as exc:
        res["error"] = f"commit list unreadable: {type(exc).__name__}"
    return res


def _require_lock() -> dict:
    if _LOCK is None:
        raise RuntimeError("Release lock not loaded. Run C.create_or_load_lock() first.")
    return _LOCK


def locked_entry(path_key: str) -> dict:
    lock = _require_lock()
    if path_key not in lock["files"]:
        raise RuntimeError(f"{path_key} is not part of release lock {lock['lock_sha256'][:12]}")
    return lock["files"][path_key]


def _load_local_sha() -> dict:
    return load_json(LOCAL_SHA_PATH) if LOCAL_SHA_PATH.exists() else {}


def _record_local_sha(path_key: str, sha256: str) -> None:
    d = _load_local_sha()
    if path_key in d and d[path_key] != sha256:
        raise RuntimeError(f"{path_key}: sha256 {sha256} differs from the one recorded earlier "
                           f"({d[path_key]}) although size and git id match the lock. Stop and investigate.")
    if d.get(path_key) == sha256:
        return
    d[path_key] = sha256
    save_json(d, LOCAL_SHA_PATH)


def expected_sha256(path_key: str):
    e = locked_entry(path_key)
    if e.get("sha256"):
        return e["sha256"]
    if path_key == CANARY_BAS_PATH:
        return CANARY_BAS_SHA256
    return _load_local_sha().get(path_key)


def verify_file(path, path_key: str) -> dict:
    """Check a file against the lock: size, then sha256 (LFS files) or git blob id (other files). For
    non-LFS files the sha256 must also equal the canary or the value recorded on first verified download."""
    p = Path(path)
    if not p.exists():
        return {"ok": False, "reason": "missing"}
    e = locked_entry(path_key)
    size = p.stat().st_size
    if size != e["size"]:
        return {"ok": False, "reason": f"size {size} != locked {e['size']}"}
    need_git = not e.get("sha256")
    h = hash_file(p, want_git_sha1=need_git)
    if e.get("sha256"):
        if h["sha256"] != e["sha256"]:
            return {"ok": False, "reason": f"sha256 {h['sha256']} != locked {e['sha256']}", **h}
    else:
        if h["git_sha1"] != e["blob_id"]:
            return {"ok": False, "reason": f"git blob id {h['git_sha1']} != locked {e['blob_id']}", **h}
        exp = expected_sha256(path_key)
        if exp and h["sha256"] != exp:
            return {"ok": False, "reason": f"sha256 {h['sha256']} != expected {exp}", **h}
    return {"ok": True, "reason": None, **h}


def load_manifest(refresh: bool = False) -> list:
    """Drive folder listing via gdown, cached on Drive. Used only as the last download source and for a
    drift report; the lock, not this listing, decides what is correct."""
    if MANIFEST_CACHE.exists() and not refresh:
        return load_json(MANIFEST_CACHE)
    r = subprocess.run(["gdown", DRIVE_URL, "--folder", "--json", "--quiet"], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError("Could not list the Drive folder: " + r.stderr[-500:])
    manifest = json.loads(r.stdout)
    save_json(manifest, MANIFEST_CACHE)
    log_event("manifest", "listed", files=len(manifest))
    return manifest


def manifest_diff_vs_lock(manifest: list, lock: dict | None = None) -> dict:
    """Informational drift report of a Drive listing against the lock (paths, and sizes when present)."""
    lock = lock or _require_lock()
    paths = {it["path"]: it for it in manifest}
    only_drive = sorted(set(paths) - set(lock["files"]))
    only_lock = sorted(set(lock["files"]) - set(paths))
    size_diff = [p for p in sorted(set(paths) & set(lock["files"]))
                 if paths[p].get("size") not in (None, "") and int(paths[p]["size"]) != lock["files"][p]["size"]]
    return {"drive_files": len(manifest), "lock_files": len(lock["files"]), "only_on_drive": only_drive,
            "only_in_lock": only_lock, "size_differs": size_diff}


def local_path(path_key: str) -> Path:
    return LOCAL_DATA / path_key


def _vault_path(path_key: str) -> Path:
    return VAULT_DIR / path_key


def vault_store(path_key: str, src) -> str:
    """Copy a verified file into the Drive vault when it is small enough. Returns a status string."""
    e = locked_entry(path_key)
    if e["size"] > VAULT_MAX_BYTES:
        return "too_large"
    dest = _vault_path(path_key)
    if dest.exists() and verify_file(dest, path_key)["ok"]:
        return "already"
    copy_atomic(src, dest)
    v = verify_file(dest, path_key)
    if not v["ok"]:
        dest.unlink(missing_ok=True)
        raise RuntimeError(f"Vault copy of {path_key} failed verification: {v['reason']}")
    return "stored"


def _hf_download_to(path_key: str, part: Path) -> None:
    ensure_hf_login()
    from huggingface_hub import hf_hub_download
    stage = LOCAL_DATA / ".stage" / hashlib.sha1(path_key.encode()).hexdigest()[:12]
    shutil.rmtree(stage, ignore_errors=True)
    stage.mkdir(parents=True, exist_ok=True)
    try:
        got = Path(hf_hub_download(repo_id=HF_REPO_ID, repo_type=HF_REPO_TYPE, filename=path_key,
                                   revision=_require_lock()["commit"], local_dir=str(stage)))
        if got.is_symlink():
            shutil.copyfile(got, part)
        else:
            os.replace(got, part)
    finally:
        shutil.rmtree(stage, ignore_errors=True)


def _drive_download_to(path_key: str, part: Path) -> None:
    import gdown
    hits = [it for it in load_manifest() if it["path"] == path_key]
    if len(hits) != 1:
        raise RuntimeError(f"{path_key}: {len(hits)} entries in the Drive listing")
    gdown.download(url=hits[0]["url"], output=str(part), quiet=False)
    if not (part.exists() and part.stat().st_size > 0):
        raise RuntimeError("gdown returned without a file")


def fetch_verified(path_key: str, use_vault: bool = True, store_vault: bool = True,
                   allow_drive: bool = True, min_free_gb: float = MIN_FREE_GB) -> Path:
    """Return a local copy of a release file that is proven identical to the lock.

    Source order: existing scratch copy, Drive vault, Hugging Face at the pinned commit, Drive listing.
    Every candidate is downloaded to a .part file and verified before it is moved into place; a candidate
    that fails is deleted and the next source is tried. If none verifies, RuntimeError lists every failure."""
    entry = locked_entry(path_key)
    dest = LOCAL_DATA / path_key
    dest.parent.mkdir(parents=True, exist_ok=True)
    errors = []
    if dest.exists():
        v = verify_file(dest, path_key)
        if v["ok"]:
            pin(dest)
            return dest
        errors.append(f"scratch copy rejected: {v['reason']}")
        dest.unlink(missing_ok=True)
    if entry["size"] > 1e8:
        ensure_free_space(min_free_gb)
    part = dest.with_name(dest.name + ".part")
    sources = []
    if use_vault and _vault_path(path_key).exists():
        sources.append(("vault", lambda: shutil.copyfile(_vault_path(path_key), part)))
    sources.append(("huggingface", lambda: _hf_download_to(path_key, part)))
    if allow_drive:
        sources.append(("drive", lambda: _drive_download_to(path_key, part)))
    for name, producer in sources:
        part.unlink(missing_ok=True)
        try:
            producer()
            v = verify_file(part, path_key)
            if not v["ok"]:
                raise RuntimeError(f"verification failed: {v['reason']}")
            if not entry.get("sha256"):
                _record_local_sha(path_key, v["sha256"])
            os.replace(part, dest)
        except Exception as exc:
            part.unlink(missing_ok=True)
            errors.append(f"{name}: {type(exc).__name__}: {str(exc)[:300]}")
            log_event("fetch", "source_failed", path=path_key, source=name, error=errors[-1])
            continue
        try:
            vault_status = vault_store(path_key, dest) if store_vault else "skipped"
        except Exception as exc:
            vault_status = f"FAILED: {type(exc).__name__}: {str(exc)[:200]}"
            print(f"WARNING: {path_key} is verified but could not be stored in the vault ({vault_status}).")
        pin(dest)
        try:
            log_event("fetch", "ok", path=path_key, source=name, bytes=entry["size"], vault=vault_status)
        except Exception as exc:
            print(f"WARNING: run log write failed ({type(exc).__name__}).")
        return dest
    raise RuntimeError(f"Could not obtain a verified copy of {path_key}. Failures:\n  " + "\n  ".join(errors))


def vault_fill(prefixes=("bas/", "ball/", "raw/", "mot/", "README.md", "CHANGES_", ".gitattributes"),
               progress_every: int = 25) -> dict:
    """Fetch and vault every lock file that is small enough and matches a prefix. Files above
    VAULT_MAX_BYTES are listed as skipped."""
    lock = _require_lock()
    todo = [p for p in sorted(lock["files"]) if any(p.startswith(x) for x in prefixes)]
    stored = already = skipped = 0
    skipped_files = []
    for i, p in enumerate(todo, 1):
        e = lock["files"][p]
        if e["size"] > VAULT_MAX_BYTES:
            skipped += 1
            skipped_files.append(p)
            continue
        dest = _vault_path(p)
        if dest.exists() and verify_file(dest, p)["ok"]:
            already += 1
            continue
        got = fetch_verified(p, store_vault=True)
        stored += 1
        release(got)
        if i % progress_every == 0:
            print(f"  vault fill: {i}/{len(todo)}")
    return {"considered": len(todo), "stored_now": stored, "already_in_vault": already,
            "skipped_too_large": skipped, "skipped_files": skipped_files}


def vault_verify_all() -> dict:
    """Re-hash every file in the vault against the lock (run before relying on the vault)."""
    lock = _require_lock()
    ok, bad, missing_small = 0, [], []
    for p, e in sorted(lock["files"].items()):
        dest = _vault_path(p)
        if dest.exists():
            v = verify_file(dest, p)
            if v["ok"]:
                ok += 1
            else:
                bad.append({"path": p, "reason": v["reason"]})
        elif e["size"] <= VAULT_MAX_BYTES:
            missing_small.append(p)
    return {"verified": ok, "bad": bad, "small_files_not_in_vault": missing_small}


import re


def release_facts_payload() -> dict:
    half_rows = [dict(match_id=m, half=h, **dict(zip(HALF_FACT_FIELDS, v)))
                 for (m, h), v in sorted(RELEASE_HALF_FACTS.items())]
    return {
        "source": RELEASE_FACTS_SOURCE,
        "half_facts": half_rows,
        "half_fact_totals": HALF_FACT_TOTALS,
        "v12_counts": {m: dict(zip(("frames_h1", "frames_h2", "objects", "events"), v))
                       for m, v in V12_COUNTS.items()},
        "v12_count_totals": V12_COUNT_TOTALS,
        "v11_event_table": {m: dict(zip(V11_EVENT_FIELDS, v)) for m, v in V11_EVENT_TABLE.items()},
        "v11_event_totals": V11_EVENT_TOTALS,
        "placeholder_removed_v12": {f"{m}_H{h}": n for (m, h), n in PLACEHOLDER_REMOVED_V12.items()},
        "placeholder_removed_total": PLACEHOLDER_REMOVED_TOTAL,
        "known_duplicate_extra_events": KNOWN_DUPLICATE_EXTRA,
        "halfway_events": HALFWAY_EVENTS,
        "mp4_start_1s_halves": sorted(f"{m}_H{h}" for m, h in MP4_START_1S_HALVES),
        "sync_residual_frames": {f"{m}_H{h}": n for (m, h), n in SYNC_RESIDUAL_FRAMES.items()},
        "sync_not_measurable": list(SYNC_NOT_MEASURABLE),
        "split": {k: list(v) for k, v in SPLIT.items()},
        "gate_e_v10_recorded": {"source": GATE_E_V10_SOURCE,
                                "rows": [dict(match_id=m, half=h, frame_count_diff=d, first_pts_seconds=p)
                                         for (m, h, d, p) in GATE_E_V10_RECORDED]},
        "canary": {"path": CANARY_BAS_PATH, "sha256": CANARY_BAS_SHA256, "bytes": CANARY_BAS_BYTES,
                   "v10_pilot_sha256": PILOT_V10_BAS_SHA256, "v10_pilot_bytes": PILOT_V10_BAS_BYTES},
        "pin": {"repo_id": HF_REPO_ID, "commit_prefix": PIN_COMMIT_PREFIX, "release": PIN_RELEASE_LABEL,
                "older": OLDER_COMMIT_PREFIXES},
    }


def seed_state() -> dict:
    """Write the embedded release facts to Drive. Idempotent; an existing file with different content
    raises (a changed seed must be a visible decision)."""
    require_drive()
    SEED_DIR.mkdir(parents=True, exist_ok=True)
    dest = SEED_DIR / "release_facts_v1_2.json"
    meta = ("seeded_at", "seeded_by")
    body = {"seeded_by": f"common_v12.py v{COMMON_VERSION}",
            **json.loads(json.dumps(release_facts_payload(), default=str))}
    if dest.exists():
        cur = {k: v for k, v in load_json(dest).items() if k not in meta}
        new = {k: v for k, v in body.items() if k not in meta}
        if cur != new:
            raise RuntimeError(f"Seed file {dest} exists with different content. Compare it with "
                               "common_v12.py before deciding which is right.")
        status = "unchanged"
    else:
        save_json({**body, "seeded_at": now_utc()}, dest)
        status = "written"
    print("Seed state:", status)
    log_event("seed", "seed_state", status=status)
    return {"release_facts_v1_2.json": status}


def load_seed() -> dict:
    p = SEED_DIR / "release_facts_v1_2.json"
    if not p.exists():
        raise RuntimeError(f"Seed file missing: {p}. Run C.seed_state() first.")
    return load_json(p)


def read_decisions() -> list:
    if not DECISIONS_PATH.exists():
        return []
    out = []
    for line in DECISIONS_PATH.read_text(encoding="utf-8").splitlines():
        if line.strip():
            out.append(json.loads(line))
    return out


def record_decision(scope: str, decision: str, reason: str, decided_by: str) -> dict:
    """Append one human decision about a match ('132831') or a half ('132831:H1'). Nothing else in this
    module may lift a hold. Call it only when the researcher has decided; the reason is stored verbatim."""
    if not re.fullmatch(r"\d{6}(:H[12])?", scope):
        raise ValueError("scope must look like '132831' or '132831:H1'")
    if scope.split(":")[0] not in ALL_MATCHES:
        raise ValueError(f"unknown match in scope {scope}")
    if decision not in DECISION_CHOICES:
        raise ValueError(f"decision must be one of {DECISION_CHOICES}")
    if len(reason.strip()) < 30 or not decided_by.strip():
        raise ValueError("give a reason of at least 30 characters and a decided_by name")
    rec = {"ts": now_utc(), "scope": scope, "decision": decision, "reason": reason.strip(),
           "decided_by": decided_by.strip(), "lock_sha256": _LOCK["lock_sha256"] if _LOCK else None}
    lines = [json.dumps(r) for r in read_decisions()] + [json.dumps(rec)]

    def w(tmp):
        Path(tmp).write_text("\n".join(lines) + "\n", encoding="utf-8")
    _atomic_write_bytes(DECISIONS_PATH, w)
    log_event("decision", "recorded", scope=scope, decision=decision)
    return rec


def hold_status(match_id: str, half: int | None = None) -> dict:
    """Effective usability of a match or half. Latest half-level decision wins, then latest match-level
    decision, then the default (held for the two matches in HOLD_DEFAULTS, usable otherwise)."""
    m = str(match_id)
    decisions = read_decisions()

    def latest(scope):
        hits = [d for d in decisions if d["scope"] == scope]
        return hits[-1] if hits else None
    d = (latest(f"{m}:H{half}") if half else None) or latest(m)
    if d is not None:
        if d["decision"] == "RELEASE_TO_USABLE":
            return {"usable": True, "state": "RELEASED_BY_DECISION", "reason": None, "decision": d}
        return {"usable": False, "state": d["decision"], "reason": f"{d['decision']}: {d['reason']}",
                "decision": d}
    if m in HOLD_DEFAULTS:
        return {"usable": False, "state": "HOLD_PENDING_REVIEW", "reason": HOLD_DEFAULTS[m], "decision": None}
    return {"usable": True, "state": "NORMAL", "reason": None, "decision": None}


def _cells(line: str) -> list:
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    return [c.strip() for c in s.split("|")]


def _is_sep(line: str) -> bool:
    s = line.strip()
    return s.startswith("|") and "---" in s and re.fullmatch(r"[\s|:\-]+", s) is not None


def parse_markdown_tables(text: str) -> list:
    """Every pipe table in a markdown text as {heading, header, rows} (cells are stripped strings)."""
    lines = text.splitlines()
    tables, i, heading = [], 0, None
    while i < len(lines):
        ln = lines[i].strip()
        if ln.startswith("#"):
            heading = ln.lstrip("#").strip()
        if ln.startswith("|") and i + 1 < len(lines) and _is_sep(lines[i + 1]):
            header, rows, j = _cells(ln), [], i + 2
            while j < len(lines) and lines[j].strip().startswith("|"):
                rows.append(_cells(lines[j]))
                j += 1
            tables.append({"heading": heading, "header": header, "rows": rows})
            i = j
            continue
        i += 1
    return tables


def to_int(cell: str):
    s = re.sub(r"[*,\s ]", "", str(cell))
    return int(s) if re.fullmatch(r"-?\d+", s) else None


def _match_of(cell: str):
    m = re.match(r"\s*\**\s*(\d{6})\b", str(cell))
    return m.group(1) if m else None


def _half_of(cell: str):
    s = str(cell).strip().lower()
    return {"1st": 1, "2nd": 2, "1": 1, "2": 2}.get(s)


def find_table(tables: list, must_have: list):
    for t in tables:
        hdr = " | ".join(h.lower() for h in t["header"])
        if all(k.lower() in hdr for k in must_have):
            return t
    return None


def crosscheck_release_notes(v11_text: str, v12_text: str) -> dict:
    """Compare the embedded release facts with the live CHANGES_v1_1.md / CHANGES_v1_2.md tables and
    statements. Returns {'problems': [...], 'checked': {...}}. Any problem means the embedded facts and the
    notes disagree: stop and look before trusting either."""
    problems, checked = [], {}
    t11, t12 = parse_markdown_tables(v11_text), parse_markdown_tables(v12_text)

    fr = find_table(t11, ["v1.0 annotated", "dropped before", "dropped after", "v1.1 frames",
                          "video frames", "video size"])
    if fr is None:
        problems.append("v1.1 notes: 'Frames per half' table not found (format changed?)")
    else:
        seen = 0
        for r in fr["rows"]:
            m, h = _match_of(r[0]), _half_of(r[1]) if len(r) > 1 else None
            if m is None:
                if r and "all" in r[0].lower():
                    tot = [to_int(x) for x in r[2:7]]
                    exp = [HALF_FACT_TOTALS[k] for k in ("v10_annotated", "dropped_before", "dropped_after",
                                                          "v11_frames", "video_frames")]
                    if tot != exp:
                        problems.append(f"frames totals row {tot} != embedded {exp}")
                continue
            got = tuple(to_int(x) for x in r[2:7]) + (r[7].replace("×", "x").strip(),)
            exp = RELEASE_HALF_FACTS.get((m, h))
            seen += 1
            if exp is None:
                problems.append(f"frames table: unknown ({m}, {h})")
            elif got != exp:
                problems.append(f"frames table {m} H{h}: notes {got} != embedded {exp}")
        checked["frames_rows"] = seen
        if seen != 20:
            problems.append(f"frames table has {seen} half rows, expected 20")

    ev = find_table(t11, ["v1.0 events", "third period removed", "before video start", "v1.1 events"])
    if ev is None:
        problems.append("v1.1 notes: 'Ball action events per match' table not found")
    else:
        seen = 0
        for r in ev["rows"]:
            m = _match_of(r[0])
            if m is None:
                if r and "all" in r[0].lower():
                    tot = [to_int(x) for x in r[1:6]]
                    exp = [V11_EVENT_TOTALS[k] for k in V11_EVENT_FIELDS]
                    if tot != exp:
                        problems.append(f"events totals row {tot} != embedded {exp}")
                continue
            got, exp = tuple(to_int(x) for x in r[1:6]), V11_EVENT_TABLE.get(m)
            seen += 1
            if got != exp:
                problems.append(f"events table {m}: notes {got} != embedded {exp}")
        checked["v11_event_rows"] = seen
        if seen != 10:
            problems.append(f"events table has {seen} match rows, expected 10")

    ct = find_table(t12, ["1st half frames", "2nd half frames", "objects", "ball-action events"])
    if ct is None:
        problems.append("v1.2 notes: 'Counts' table not found")
    else:
        seen = 0
        for r in ct["rows"]:
            m = _match_of(r[0])
            if m is None:
                if r and "all" in r[0].lower():
                    tot = [to_int(x) for x in r[1:5]]
                    exp = [V12_COUNT_TOTALS[k] for k in ("frames_h1", "frames_h2", "objects", "events")]
                    if tot != exp:
                        problems.append(f"counts totals row {tot} != embedded {exp}")
                continue
            got, exp = tuple(to_int(x) for x in r[1:5]), V12_COUNTS.get(m)
            seen += 1
            if got != exp:
                problems.append(f"counts table {m}: notes {got} != embedded {exp}")
        checked["v12_count_rows"] = seen
        if seen != 10:
            problems.append(f"counts table has {seen} match rows, expected 10")

    flat12 = re.sub(r"\s+", " ", v12_text)
    for needle in ("718 object annotations", "392 events", "205 cases", "187", "2,278",
                   "M7 1, M9 3, M10 1", "`info.id` is `901` to `920`"):
        if needle not in flat12:
            problems.append(f"v1.2 notes: expected statement not found: {needle!r}")
    m = re.search(r"mp4 video stream starts at 1\.000 s:(.*?)In those files", flat12)
    if m is None:
        problems.append("v1.2 notes: list of mp4-start-1.000 s halves not found")
    else:
        halves = {(a, 1 if b == "1st" else 2) for a, b in re.findall(r"(\d{6}) (1st|2nd)", m.group(1))}
        checked["mp4_start_1s_halves"] = len(halves)
        if halves != set(MP4_START_1S_HALVES):
            problems.append(f"mp4-start halves in notes {sorted(halves)} != embedded "
                            f"{sorted(MP4_START_1S_HALVES)}")
    rem = re.search(r"Removed per half: (.*?)\.", flat12)
    if rem is None:
        problems.append("v1.2 notes: 'Removed per half' list not found")
    else:
        got = {(a, 1 if b == "1st" else 2): int(n) for a, b, n in re.findall(r"(\d{6}) (1st|2nd) \((\d+)\)", rem.group(1))}
        if got != PLACEHOLDER_REMOVED_V12:
            problems.append(f"placeholder removal per half in notes {got} != embedded {PLACEHOLDER_REMOVED_V12}")
    return {"problems": problems, "checked": checked}


def readme_check(readme_text: str) -> list:
    flat = re.sub(r"\s+", " ", readme_text)
    problems = []
    for needle in ("release v1.2", "21,428"):
        if needle not in flat:
            problems.append(f"README does not contain {needle!r}")
    return problems


def _to_int_ms(value):
    if isinstance(value, bool):
        raise ValueError("bool is not a position")
    if isinstance(value, int):
        return value
    f = float(str(value))
    if f != int(f):
        raise ValueError(f"non-integer position {value!r}")
    return int(f)


def load_bas_v12(path):
    """v1.2 BAS as a DataFrame. `position_ms` is milliseconds from the first decoded frame of the event's
    half (per half, both halves start at 0). `frame` is the 1-based video frame given by the release.
    Every event is kept; exact duplicates are flagged in `dup_extra` (the second and later copies)."""
    import pandas as pd
    bas = load_json(path)
    actions = bas.get("actions")
    if not isinstance(actions, list):
        raise RuntimeError(f"{path}: no 'actions' list")
    recs, seen = [], {}
    for i, e in enumerate(actions):
        key = json.dumps(e, sort_keys=True, default=str)
        dup_extra = key in seen
        seen[key] = seen.get(key, 0) + 1
        gt = str(e.get("gameTime", ""))
        half = 0
        if " - " in gt:
            try:
                half = int(gt.split(" - ", 1)[0])
            except ValueError:
                half = 0
        raw_pos = e.get("position")
        try:
            pos = _to_int_ms(raw_pos)
        except (TypeError, ValueError) as exc:
            raise RuntimeError(f"{path}: action {i} has unusable position {raw_pos!r}: {exc}")
        recs.append({"raw_index": i, "half": half, "position_ms": pos,
                     "position_type": type(raw_pos).__name__, "frame": e.get("frame"),
                     "gameTime": e.get("gameTime"), "label": e.get("label"), "team": e.get("team"),
                     "player_id": str(e.get("player_id")), "dup_extra": dup_extra})
    df = pd.DataFrame(recs)
    meta = {"match_id": str(bas.get("match_id")), "fps": bas.get("fps"), "clock": bas.get("clock"),
            "n_actions": len(actions), "top_keys": sorted(bas.keys())}
    return df, meta


def _expected_game_time(half: int, pos_ms: int) -> str:
    return f"{half} - {pos_ms // 60000}:{(pos_ms // 1000) % 60:02d}"


def audit_bas_v12(df, meta: dict, match_id: str) -> dict:
    """Structural audit of one v1.2 BAS file against the release notes. Returns {'stats', 'problems'};
    problems are (severity, message) with severity STOP (structure or counts contradict the notes) or WARN
    (a documented property could not be reproduced exactly)."""
    m = str(match_id)
    problems, stats = [], {}

    def stop(msg):
        problems.append(("STOP", msg))

    def warn(msg):
        problems.append(("WARN", msg))

    n = len(df)
    stats["n_events"] = n
    if n != V12_EVENTS[m]:
        stop(f"{m}: {n} events, release notes say {V12_EVENTS[m]}")
    if meta.get("match_id") != m:
        stop(f"{m}: file says match_id {meta.get('match_id')!r}")
    try:
        fps_ok = float(meta.get("fps")) == 25.0
    except (TypeError, ValueError):
        fps_ok = False
    if not fps_ok:
        stop(f"{m}: fps field {meta.get('fps')!r}, expected 25")
    if not (isinstance(meta.get("clock"), str) and meta["clock"].strip()):
        stop(f"{m}: top-level 'clock' field missing or empty (the v1.1+ files state the clock convention)")
    stats["clock"] = meta.get("clock")
    types = df.position_type.value_counts().to_dict() if n else {}
    stats["position_types"] = types
    if set(types) - {"str"}:
        warn(f"{m}: position is not always a string: {types}")
    bad_half = df[~df.half.isin(HALVES)]
    if len(bad_half):
        stop(f"{m}: {len(bad_half)} event(s) outside halves 1 and 2 (half values {sorted(set(bad_half.half))})")
    bad_label = df[~df.label.isin(SOCCERTRACK_12_CLASSES)]
    if len(bad_label):
        stop(f"{m}: unknown labels {sorted(set(map(str, bad_label.label)))}")
    if (df.position_ms < 0).any():
        stop(f"{m}: negative position present")
    fr_ok = df.frame.map(lambda v: isinstance(v, numbers.Integral) and not isinstance(v, bool))
    if not fr_ok.all():
        stop(f"{m}: {int((~fr_ok).sum())} event(s) without an integer 'frame'")
    sane = df[fr_ok & df.half.isin(HALVES)]
    out_of_range = 0
    for h in HALVES:
        N = V12_GSR_FRAMES[(m, h)]
        hh = sane[sane.half == h]
        out_of_range += int(((hh.frame < 1) | (hh.frame > N)).sum())
    if out_of_range:
        stop(f"{m}: {out_of_range} event(s) with frame outside 1..N of their half")
    base = (sane.position_ms + 20) // FRAME_MS + 1
    halfway = (sane.position_ms % FRAME_MS) == 20
    later = halfway & (sane.frame == base)
    earlier = halfway & (sane.frame == base - 1)
    normal_bad = (~halfway) & (sane.frame != base)
    halfway_bad = halfway & ~(later | earlier)
    stats.update({"halfway_events": int(halfway.sum()), "halfway_later_frame": int(later.sum()),
                  "halfway_earlier_frame": int(earlier.sum())})
    if int(normal_bad.sum()) or int(halfway_bad.sum()):
        stop(f"{m}: frame rule violated by {int(normal_bad.sum())} normal and {int(halfway_bad.sum())} "
             "halfway event(s) (frame == floor(p/40+0.5)+1, or the earlier frame when p mod 40 == 20)")
    gt_bad = sane[[str(g) != _expected_game_time(int(h), int(p))
                   for g, h, p in zip(sane.gameTime, sane.half, sane.position_ms)]]
    stats["gameTime_mismatches"] = len(gt_bad)
    if len(gt_bad):
        warn(f"{m}: {len(gt_bad)} gameTime value(s) differ from '<half> - m:ss' of the position, e.g. "
             f"{gt_bad[['gameTime', 'position_ms']].head(3).values.tolist()}")
    dups = int(df.dup_extra.sum())
    stats["exact_duplicate_extra"] = dups
    if dups != KNOWN_DUPLICATE_EXTRA.get(m, 0):
        warn(f"{m}: {dups} exact duplicate event(s); the notes list {KNOWN_DUPLICATE_EXTRA.get(m, 0)}")
    stats["per_half"] = {int(h): int((df.half == h).sum()) for h in HALVES}
    stats["per_class"] = {str(k): int(v) for k, v in df.label.value_counts().items()}
    stats["position_range_ms"] = {int(h): [int(df[df.half == h].position_ms.min()),
                                           int(df[df.half == h].position_ms.max())]
                                  for h in HALVES if (df.half == h).any()}
    return {"match_id": m, "stats": stats, "problems": problems}


def predict_window_count(n_frames: int) -> int:
    end = (int(n_frames) - 1) * FRAME_MS
    limit = end - ANT_MS
    return 0 if limit < OBS_MS else (limit - OBS_MS) // STRIDE_MS + 1


def predicted_windows_table():
    import pandas as pd
    rows = []
    for m in ALL_MATCHES:
        for h in HALVES:
            n = V12_GSR_FRAMES[(m, h)]
            rows.append({"match_id": m, "half": h, "gsr_frames": n, "half_end_ms": (n - 1) * FRAME_MS,
                         "predicted_windows": predict_window_count(n),
                         "predicted_windows_if_v10_frames": predict_window_count(RELEASE_HALF_FACTS[(m, h)][0])})
    return pd.DataFrame(rows)


def _video_ok(ref_ms: int, video_frames, bound: str) -> bool:
    if bound == "none" or video_frames is None:
        return True
    last_idx = video_frames - 1
    ok = (ref_ms - OBS_MS) >= 0 and (ref_ms - int(1000 / GRID_FPS)) // FRAME_MS <= last_idx
    if bound == "observation+future":
        ok = ok and (ref_ms + ANT_MS) // FRAME_MS <= last_idx
    return bool(ok)


def build_windows(match_id: str, bas_df, gsr_frames: dict, video_frames: dict | None = None,
                  bound: str = VIDEO_BOUND):
    """Every window whose observation and future both lie inside the half, on the v1.2 half-local clock.
    Reference times are 30,000 + 5,000 j ms. Targets are events with ref < position <= ref + 5,000 in the
    same half. Numbering follows the v1.0 track (`<match>_H<half>_<n:04d>, n from 0`).

    Flags: period_ok (always True by construction), video_ok, half_usable (hold registry), usable_core
    (all three). `state_missing_frames`, `state_ok` and `usable` stay empty until attach_state() has seen the
    GSR arrays."""
    import pandas as pd
    m = str(match_id)
    recs = []
    for half in HALVES:
        N = int(gsr_frames[half])
        V = None if video_frames is None else int(video_frames[half])
        end = (N - 1) * FRAME_MS
        hs = hold_status(m, half)
        hb = bas_df[bas_df.half == half]
        ref, n = OBS_MS, 0
        while ref <= end - ANT_MS:
            fut = hb[(hb.position_ms > ref) & (hb.position_ms <= ref + ANT_MS)]
            raw = [{"raw_index": int(t.raw_index), "label": t.label, "player_id": t.player_id, "team": t.team,
                    "position_ms": int(t.position_ms), "frame": int(t.frame),
                    "time_to_action_ms": int(t.position_ms - ref), "dup_extra": bool(t.dup_extra)}
                   for t in fut.itertuples()]
            baa = [{**t, "class_index": BAA_CLASS_TO_INDEX[t["label"]],
                    "normalized_time": t["time_to_action_ms"] / ANT_MS}
                   for t in raw if t["label"] in BAA_CLASS_TO_INDEX]
            v_ok = _video_ok(ref, V, bound)
            recs.append({
                "sample_id": f"{m}_H{half}_{n:04d}", "match_id": m, "half": half, "reference_ms": ref,
                "observation_start_ms": ref - OBS_MS, "future_end_ms": ref + ANT_MS,
                "observation_start_frame": (ref - OBS_MS) // FRAME_MS, "observation_end_frame": ref // FRAME_MS,
                "reference_s": ref / 1000.0, "raw_action_count": len(raw), "baa_action_count": len(baa),
                "raw_targets": json.dumps(raw), "baa_targets": json.dumps(baa),
                "unknown_labels": json.dumps([t["label"] for t in raw if t["label"] not in SOCCERTRACK_12_CLASSES]),
                "exact_duplicate_targets": int(sum(1 for t in raw if t["dup_extra"])),
                "period_ok": True, "video_ok": v_ok, "video_bound": bound,
                "half_usable": hs["usable"], "hold_state": hs["state"], "hold_reason": hs["reason"],
                "usable_core": bool(v_ok and hs["usable"]),
                "state_missing_frames": None, "state_ok": None, "usable": None,
            })
            n += 1
            ref += STRIDE_MS
    df = pd.DataFrame(recs)
    if df.empty:
        raise RuntimeError(f"{m}: no windows were generated")
    return df


def refresh_holds(win_df):
    """Recompute half_usable / hold_* / usable_core / usable from the current hold registry, without
    rebuilding windows (use after record_decision())."""
    import pandas as pd
    df = win_df.copy().reset_index(drop=True)
    cache = {}
    for (m, h) in df[["match_id", "half"]].drop_duplicates().itertuples(index=False):
        cache[(m, int(h))] = hold_status(m, int(h))
    df["half_usable"] = [cache[(m, int(h))]["usable"] for m, h in zip(df.match_id, df.half)]
    df["hold_state"] = [cache[(m, int(h))]["state"] for m, h in zip(df.match_id, df.half)]
    df["hold_reason"] = [cache[(m, int(h))]["reason"] for m, h in zip(df.match_id, df.half)]
    df["usable_core"] = df.period_ok & df.video_ok & df.half_usable
    has_state = df.state_ok.notna()
    df["usable"] = pd.Series([None] * len(df), dtype=object)
    df.loc[has_state, "usable"] = (df.usable_core & df.state_ok.astype(bool))[has_state]
    return df


def attach_state(win_df, has_state_by_half: dict):
    """Fill state_missing_frames / state_ok / usable from per-half boolean arrays (True where the frame has
    at least one tactical entity). A window is state_ok when the number of observation frames without
    state is <= STATE_MAX_MISSING_FRAMES."""
    import numpy as np
    df = win_df.copy().reset_index(drop=True)
    miss = np.zeros(len(df), dtype=np.int64)
    for (m, h), idx in df.groupby(["match_id", "half"]).groups.items():
        hs = np.asarray(has_state_by_half[(str(m), int(h))], dtype=bool)
        cs = np.concatenate([[0], np.cumsum(hs.astype(np.int64))])
        pos = df.index.get_indexer(idx)
        s = df.observation_start_frame.values[pos]
        e = df.observation_end_frame.values[pos]
        if e.max() > len(hs):
            raise RuntimeError(f"{m} H{h}: window reaches frame {e.max()} but only {len(hs)} frames of state")
        miss[pos] = (e - s) - (cs[e] - cs[s])
    df["state_missing_frames"] = miss
    df["state_ok"] = miss <= STATE_MAX_MISSING_FRAMES
    df["usable"] = df.usable_core.astype(bool) & df.state_ok
    return df


def window_stats(win_df, bas_df) -> dict:
    """Summary numbers of a window table (same idea as the pilot's benchmark summary)."""
    grp = win_df.baa_action_count.map(lambda c: "0 actions" if c == 0 else ("1 action" if c == 1 else "2+ actions"))
    assign = {}
    for s in win_df.itertuples():
        for t in json.loads(s.raw_targets):
            assign[t["raw_index"]] = assign.get(t["raw_index"], 0) + 1
    elig = bas_df[bas_df.label.isin(BAA_CLASS_TO_INDEX) & bas_df.half.isin(HALVES)]
    uncovered = int((~elig.raw_index.isin(set(assign))).sum())
    return {"windows_total": int(len(win_df)), "windows_h1": int((win_df.half == 1).sum()),
            "windows_h2": int((win_df.half == 2).sum()),
            "target_groups": {k: int(v) for k, v in grp.value_counts().items()},
            "raw_targets": int(win_df.raw_action_count.sum()), "baa_targets": int(win_df.baa_action_count.sum()),
            "uncovered_eligible": uncovered, "max_assignments_per_action": max(assign.values()) if assign else 0,
            "observation_frames": sorted({int(x) for x in (win_df.observation_end_frame - win_df.observation_start_frame)})}


def check_windows_independent(win_df, bas_df, gsr_frames: dict) -> list:
    """Second implementation of the window rules (arithmetic and searchsorted, no DataFrame filtering).
    Returns problems; empty means the window table agrees with it exactly."""
    import numpy as np
    problems = []
    m = str(win_df.match_id.iloc[0])
    for h in HALVES:
        N = int(gsr_frames[h])
        w = win_df[win_df.half == h].sort_values("reference_ms")
        want = predict_window_count(N)
        if len(w) != want:
            problems.append(f"{m} H{h}: {len(w)} windows, arithmetic gives {want}")
        refs = OBS_MS + STRIDE_MS * np.arange(want)
        if len(w) == want and not np.array_equal(w.reference_ms.values, refs):
            problems.append(f"{m} H{h}: reference times are not 30,000 + 5,000 j")
        pos = np.sort(bas_df[bas_df.half == h].position_ms.values)
        cnt = np.searchsorted(pos, refs + ANT_MS, side="right") - np.searchsorted(pos, refs, side="right")
        if len(w) == want and not np.array_equal(w.raw_action_count.values, cnt):
            bad = int((w.raw_action_count.values != cnt).sum())
            problems.append(f"{m} H{h}: {bad} window(s) with a different target count than searchsorted")
        span = (int(np.searchsorted(pos, refs[-1] + ANT_MS, side="right")) -
                int(np.searchsorted(pos, OBS_MS, side="right"))) if want else 0
        if want and int(w.raw_action_count.sum()) != span:
            problems.append(f"{m} H{h}: window targets {int(w.raw_action_count.sum())} != events in "
                            f"(30,000, {int(refs[-1] + ANT_MS)}] = {span}")
    return problems


ENTITY_FRAME_STATS_V12 = {"frames_14_21": 17_799, "frames_23_25": 287, "frames_empty": 9,
                          "pct_exactly_22": 98.7}


def expected_info_id(match_id: str, half: int) -> int:
    """info.id in v1.2: 901..920, one per half in match order, first half first."""
    return 900 + 2 * MATCH_INDEX[str(match_id)] + int(half)


def parse_image_id(image_id) -> tuple:
    """v1.2 image_id = '3' + info.id + 6-digit frame. Returns (prefix, one_based_frame)."""
    s = str(image_id)
    return s[:-6], int(s[-6:])


def gsr_half_to_arrays_v12(gsr_path, match_id: str, half: int) -> tuple:
    """Two streaming passes over one v1.2 GSR half (ijson): images (frame numbering, labels, sizes) and
    annotations (tactical entities with pitch coordinates, bbox_pitch x/y_bottom_middle).

    Returns (arrays, audit). Frame index in the arrays is zero-based: index i is video frame i + 1.
    Arrays: positions_m (F,S,2) float32, presence_mask (F,S), role_code (F,S), team_code (S,),
    player_ids (S,), frame_labeled (F,). Slots are sorted by (team, player_id); a half can have more than
    22 slots (substitutions)."""
    import array
    import ijson
    import numpy as np
    m, h = str(match_id), int(half)
    gsr_path = Path(gsr_path)
    with gsr_path.open("rb") as f:
        info = next(ijson.items(f, "info", use_float=True))
    info_id = str(info.get("id"))
    prefix_expected = "3" + info_id

    ks, labs = array.array("i"), array.array("b")
    gaps = dups = bad_prefix_img = bad_file_name = lab_missing = 0
    sizes, prev = {}, None
    with gsr_path.open("rb") as f:
        for img in ijson.items(f, "images.item", use_float=True):
            prefix, k = parse_image_id(img["image_id"])
            if prefix != prefix_expected:
                bad_prefix_img += 1
            if str(img.get("file_name")) != f"{k:06d}.jpg":
                bad_file_name += 1
            if prev is not None:
                if k == prev:
                    dups += 1
                elif k != prev + 1:
                    gaps += 1
            prev = k
            lab = img.get("is_labeled")
            if lab is None:
                lab_missing += 1
                lab = True
            ks.append(k)
            labs.append(1 if lab else 0)
            wh = (int(img["width"]) if img.get("width") is not None else None,
                  int(img["height"]) if img.get("height") is not None else None)
            sizes[wh] = sizes.get(wh, 0) + 1
    n_images = len(ks)
    k_np = np.frombuffer(ks, dtype=np.int32) if n_images else np.zeros(0, dtype=np.int32)
    n_frames = int(max(int(k_np.max()) if n_images else 0, V12_GSR_FRAMES[(m, h)]))
    frame_labeled = np.zeros(n_frames, dtype=bool)
    if n_images:
        frame_labeled[k_np - 1] = np.frombuffer(labs, dtype=np.int8).astype(bool)

    fr, pid_idx = array.array("i"), array.array("i")
    xs, ys, roles = array.array("f"), array.array("f"), array.array("b")
    pids, team_of, team_conflicts = {}, {}, 0
    skipped = {"non_tactical": 0, "no_player_id": 0, "no_pitch_xy": 0, "out_of_range": 0}
    annotations_total = tactical_records = bad_prefix_ann = 0
    with gsr_path.open("rb") as f:
        for ann in ijson.items(f, "annotations.item", use_float=True):
            annotations_total += 1
            attrs = ann.get("attributes") or {}
            role = str(attrs.get("role", "")).strip().lower()
            if role not in TACTICAL_ROLES:
                skipped["non_tactical"] += 1
                continue
            tactical_records += 1
            prefix, k = parse_image_id(ann["image_id"])
            if prefix != prefix_expected:
                bad_prefix_ann += 1
            pid = attrs.get("player_id")
            if pid is None:
                skipped["no_player_id"] += 1
                continue
            bp = ann.get("bbox_pitch") or {}
            x, y = bp.get("x_bottom_middle"), bp.get("y_bottom_middle")
            if x is None or y is None:
                skipped["no_pitch_xy"] += 1
                continue
            lf = k - 1
            if not 0 <= lf < n_frames:
                skipped["out_of_range"] += 1
                continue
            pid = str(pid)
            if pid not in pids:
                pids[pid] = len(pids)
                team_of[pid] = attrs.get("team")
            elif attrs.get("team") != team_of[pid]:
                team_conflicts += 1
            fr.append(lf)
            pid_idx.append(pids[pid])
            xs.append(float(x))
            ys.append(float(y))
            roles.append(ROLE_CODE[role])

    order = sorted(pids, key=lambda p: (TEAM_CODE.get(team_of[p], 9), p))
    remap = np.empty(len(pids), dtype=np.int32)
    for slot, p in enumerate(order):
        remap[pids[p]] = slot
    F, S = n_frames, len(order)
    fr_np = np.frombuffer(fr, dtype=np.int32) if len(fr) else np.zeros(0, dtype=np.int32)
    slot_np = remap[np.frombuffer(pid_idx, dtype=np.int32)] if len(pid_idx) else np.zeros(0, dtype=np.int32)
    pos = np.full((F, S, 2), np.nan, dtype=np.float32)
    mask = np.zeros((F, S), dtype=bool)
    role = np.full((F, S), -1, dtype=np.int8)
    flat = fr_np.astype(np.int64) * max(S, 1) + slot_np
    uniq, first_idx = np.unique(flat, return_index=True)
    dup_rows = int(len(flat) - len(uniq))
    if len(uniq):
        f_i, s_i = fr_np[first_idx], slot_np[first_idx]
        pos[f_i, s_i, 0] = np.frombuffer(xs, dtype=np.float32)[first_idx]
        pos[f_i, s_i, 1] = np.frombuffer(ys, dtype=np.float32)[first_idx]
        mask[f_i, s_i] = True
        role[f_i, s_i] = np.frombuffer(roles, dtype=np.int8)[first_idx]
    per_frame = mask.sum(axis=1)
    lab = frame_labeled
    arrays = {"positions_m": pos, "presence_mask": mask, "role_code": role,
              "team_code": np.array([TEAM_CODE.get(team_of[p], -1) for p in order], dtype=np.int8),
              "player_ids": np.array(order), "frame_labeled": frame_labeled}
    unlabeled_idx = np.where(~lab[:n_images])[0] + 1 if n_images else np.zeros(0, dtype=int)
    audit = {
        "match_id": m, "half": h, "info_id": info_id, "info_id_expected": str(expected_info_id(m, h)),
        "info_name": info.get("name"), "n_images": n_images, "n_frames_array": F,
        "first_frame": int(k_np.min()) if n_images else None, "last_frame": int(k_np.max()) if n_images else None,
        "image_id_gaps": gaps, "image_id_duplicates": dups, "bad_prefix_images": bad_prefix_img,
        "bad_file_name": bad_file_name, "is_labeled_missing": lab_missing,
        "sizes": {f"{a}x{b}": c for (a, b), c in sizes.items()},
        "unlabeled_frames": int((~lab[:n_images]).sum()) if n_images else 0,
        "unlabeled_first_frames": [int(x) for x in unlabeled_idx[:12]],
        "annotations_total": annotations_total, "tactical_records": tactical_records,
        "bad_prefix_annotations": bad_prefix_ann, "slots": S, "rows_kept": int(len(uniq)),
        "duplicate_player_frame_rows": dup_rows, "team_conflicts": team_conflicts, "skipped": skipped,
        "frames_without_state": int((per_frame == 0).sum()),
        "frames_empty_labeled": int(((per_frame == 0) & lab).sum()),
        "frames_14_21": int(((per_frame >= 14) & (per_frame <= 21) & lab).sum()),
        "frames_23_25": int(((per_frame >= 23) & (per_frame <= 25) & lab).sum()),
        "frames_1_13": int(((per_frame >= 1) & (per_frame <= 13) & lab).sum()),
        "frames_over_25": int(((per_frame > 25) & lab).sum()),
        "frames_exactly_22": int(((per_frame == 22) & lab).sum()), "labeled_frames": int(lab.sum()),
        "entities_per_frame_min": int(per_frame.min()) if F else 0,
        "entities_per_frame_max": int(per_frame.max()) if F else 0,
    }
    return arrays, audit


def validate_gsr_audit(audit: dict) -> list:
    """(severity, message) problems of one half's GSR audit against the v1.2 notes."""
    m, h = audit["match_id"], audit["half"]
    tag = f"{m} H{h}"
    problems = []

    def stop(msg):
        problems.append(("STOP", f"{tag}: {msg}"))

    def warn(msg):
        problems.append(("WARN", f"{tag}: {msg}"))

    if audit["info_id"] != audit["info_id_expected"]:
        stop(f"info.id {audit['info_id']} != expected {audit['info_id_expected']}")
    if audit["n_images"] != V12_GSR_FRAMES[(m, h)]:
        stop(f"{audit['n_images']} images, release notes say {V12_GSR_FRAMES[(m, h)]}")
    if audit["image_id_gaps"] or audit["image_id_duplicates"]:
        stop(f"image_id gaps {audit['image_id_gaps']}, duplicates {audit['image_id_duplicates']}")
    if audit["first_frame"] != 1 or audit["last_frame"] != audit["n_images"]:
        stop(f"frames run {audit['first_frame']}..{audit['last_frame']} for {audit['n_images']} images")
    if audit["bad_prefix_images"] or audit["bad_prefix_annotations"]:
        stop(f"image_id prefix differs from '3'+info.id in {audit['bad_prefix_images']} image(s) and "
             f"{audit['bad_prefix_annotations']} annotation(s)")
    if audit["bad_file_name"]:
        stop(f"{audit['bad_file_name']} file_name(s) differ from <frame:06d>.jpg")
    if audit["skipped"]["out_of_range"]:
        stop(f"{audit['skipped']['out_of_range']} annotation(s) point outside the frames")
    want_size = RELEASE_HALF_FACTS[(m, h)][5]
    if set(audit["sizes"]) != {want_size}:
        stop(f"image sizes {audit['sizes']}, notes say {want_size}")
    if audit["skipped"]["no_pitch_xy"]:
        warn(f"{audit['skipped']['no_pitch_xy']} tactical record(s) without pitch x/y (v1.2 removed such records)")
    if audit["skipped"]["no_player_id"]:
        warn(f"{audit['skipped']['no_player_id']} tactical record(s) without player_id were skipped")
    if audit["duplicate_player_frame_rows"]:
        warn(f"{audit['duplicate_player_frame_rows']} duplicate (player, frame) rows")
    if audit["team_conflicts"]:
        warn(f"{audit['team_conflicts']} team label conflicts for one player id")
    if audit["is_labeled_missing"]:
        warn(f"is_labeled missing on {audit['is_labeled_missing']} image(s): treated as labelled")
    if m == M10_MATCH and h == 1 and audit["is_labeled_missing"] == 0:
        if audit["unlabeled_first_frames"][:M10_LEADING_UNLABELED_H1] != list(range(1, M10_LEADING_UNLABELED_H1 + 1)) \
                or audit["unlabeled_frames"] != M10_LEADING_UNLABELED_H1:
            warn(f"expected exactly frames 1..{M10_LEADING_UNLABELED_H1} unlabelled, found "
                 f"{audit['unlabeled_frames']} (first: {audit['unlabeled_first_frames']})")
    return problems


def summarize_gsr_audits(audits: list) -> dict:
    """Cross-half comparison with the numbers stated in CHANGES_v1_2.md ('Facts worth knowing', 'Counts').
    Everything here is a WARN-level comparison: the notes give the totals but not their exact definition."""
    problems = []
    by_match = {}
    for a in audits:
        by_match[a["match_id"]] = by_match.get(a["match_id"], 0) + a["tactical_records"]
    obj_diffs = {m: (n, V12_OBJECTS[m]) for m, n in by_match.items()
                 if len([a for a in audits if a["match_id"] == m]) == 2 and n != V12_OBJECTS[m]}
    if obj_diffs:
        problems.append(("WARN", f"tactical records per match differ from the notes' 'objects' column "
                                 f"(got, stated): {obj_diffs}"))
    full = len({a["match_id"] for a in audits}) == len(ALL_MATCHES) and len(audits) == 20
    tot = {k: sum(a[k] for a in audits) for k in ("frames_14_21", "frames_23_25", "frames_empty_labeled",
                                                  "labeled_frames", "frames_exactly_22")}
    pct = 100.0 * tot["frames_exactly_22"] / tot["labeled_frames"] if tot["labeled_frames"] else 0.0
    if full:
        exp = ENTITY_FRAME_STATS_V12
        if tot["frames_14_21"] != exp["frames_14_21"] or tot["frames_23_25"] != exp["frames_23_25"] \
                or tot["frames_empty_labeled"] != exp["frames_empty"] or abs(pct - exp["pct_exactly_22"]) > 0.05:
            problems.append(("WARN", f"entities-per-frame totals {tot} (exactly 22: {pct:.2f}%) differ from the "
                                     f"notes {exp}"))
    return {"totals": tot, "pct_exactly_22": pct, "complete": full, "problems": problems}


def load_arrays(match_id: str, half: int, root=None) -> dict:
    import numpy as np
    p = Path(root or ARRAYS_DIR) / f"{match_id}_H{half}.npz"
    with np.load(p, allow_pickle=False) as z:
        return {k: z[k] for k in z.files}


def has_state_from_arrays(arrays: dict):
    return arrays["presence_mask"].any(axis=1)


def load_ball(path) -> dict:
    import numpy as np
    with np.load(path, allow_pickle=False) as z:
        return {k: z[k] for k in z.files}


def inspect_ball(path, match_id: str, half: int) -> dict:
    """One ball npz against the v1.2 notes: keys, one row per GSR frame, frame == 1..N, NaN and status -1."""
    import numpy as np
    m, h = str(match_id), int(half)
    problems = []
    b = load_ball(path)
    keys = sorted(b)
    for need in ("frame", "x", "y", "status"):
        if need not in b:
            problems.append(("STOP", f"{m} H{h}: ball npz lacks array '{need}' (has {keys})"))
    if problems:
        return {"match_id": m, "half": h, "keys": keys, "problems": problems}
    N = V12_GSR_FRAMES[(m, h)]
    lens = {k: int(len(b[k])) for k in ("frame", "x", "y", "status")}
    if len(set(lens.values())) != 1:
        problems.append(("STOP", f"{m} H{h}: array lengths differ {lens}"))
    if lens["frame"] != N:
        problems.append(("STOP", f"{m} H{h}: {lens['frame']} ball rows, notes say one per GSR frame = {N}"))
    if not np.array_equal(b["frame"], np.arange(1, lens["frame"] + 1)):
        problems.append(("STOP", f"{m} H{h}: frame column is not 1..N"))
    nan_x, nan_y = np.isnan(b["x"]), np.isnan(b["y"])
    if not np.array_equal(nan_x, nan_y):
        problems.append(("STOP", f"{m} H{h}: x and y are NaN in different rows"))
    n_nan = int(nan_x.sum())
    st = {int(k): int(v) for k, v in zip(*np.unique(b["status"], return_counts=True))}
    if n_nan != st.get(-1, 0):
        problems.append(("WARN", f"{m} H{h}: {n_nan} NaN rows but {st.get(-1, 0)} rows with status -1"))
    if m != M10_MATCH:
        want = BALL_NAN_STABLE_V12.get((m, h), 0)
        if n_nan != want:
            problems.append(("WARN", f"{m} H{h}: {n_nan} NaN ball rows, notes list {want} filled rows"))
    elif h == 1:
        lead = bool(nan_x[:M10_LEADING_UNLABELED_H1].all())
        if not lead:
            problems.append(("WARN", f"{m} H1: first {M10_LEADING_UNLABELED_H1} ball rows are not all NaN"))
    return {"match_id": m, "half": h, "keys": keys, "rows": lens["frame"], "nan_rows": n_nan,
            "status_counts": st, "x_range": [float(np.nanmin(b["x"])), float(np.nanmax(b["x"]))]
            if n_nan < lens["frame"] else None,
            "y_range": [float(np.nanmin(b["y"])), float(np.nanmax(b["y"]))] if n_nan < lens["frame"] else None,
            "problems": problems}


def bas_class_census(bas_df) -> dict:
    """Per-class event counts for the 10 locked BAA classes, from one match's v1.2 BAS
    table. Excludes dup_extra rows (the second and later copies of an exact-duplicate
    event) so each real event counts once, and excludes classes outside BAA_10_CLASSES
    (FREE KICK, GOAL). Added 2026-09-30 - see CHANGELOG 0.5.1."""
    real = bas_df[~bas_df["dup_extra"]]
    counts = real["label"].value_counts()
    return {cls: int(counts.get(cls, 0)) for cls in BAA_10_CLASSES}


_PUBLIC_FUNCTIONS = sorted(
    n for n, o in list(globals().items())
    if callable(o) and not n.startswith("_") and getattr(o, "__module__", None) == __name__
)
