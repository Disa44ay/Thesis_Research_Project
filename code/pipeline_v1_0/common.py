"""common.py - shared module for the BAA thesis Colab notebooks (N1-N4).

Lives at:  MyDrive/Thesis_Project/code/common.py
Import in every notebook as:   import common as C      (never `from common import *`)

Why one shared file (decision 2026-09-22): during the Gate E sweep a duplicate
function definition in the notebook silently overrode a patched version. Every
helper used by more than one notebook is defined here once and nowhere else.

What this module guards against - each item is a failure actually hit in Gate E:
  1. GPU quota burned on CPU-bound work        -> require_runtime()
  2. Local disk filling from multi-GB files     -> ensure_free_space(), safe_cleanup(),
                                                  pin()/release()
  3. Session drops losing progress              -> Checkpoint (atomic write per unit)
  4. Stale in-memory skip-set re-downloading    -> Checkpoint.done() always re-reads disk
  5. Duplicate function overriding a patch      -> assert_no_shadowing()
  + HF token deleted by our own cleanup         -> cleanup never touches the token file
  + Drive "too many downloads" quota blocks     -> fetch() falls back to Hugging Face
  + Drive not mounted -> state silently written to the ephemeral local disk
                                                -> require_drive() before every write

Data-loss rule: local files under LOCAL_DATA are scratch copies of re-downloadable
source data. Nothing on Drive is ever deleted by this module. Every derived output is
written to Drive atomically (temp file + replace) and checked for size after writing.

CHANGELOG
  0.4.0 (2026-09-22)
    - NEW: N2 (visual features, GPU) support. VISUAL_FPS/VISUAL_BACKBONE/VISUAL_DIM/
      VISUAL_DTYPE locked (decision, chat, 2026-09-22): 5 FPS, ResNet-18, 512-dim,
      FP16 - matches the executed feasibility pilot's real (150, 512) result exactly
      and stays consistent with GRID_FPS already baked into N1's completed windows.
      An older, never-executed, pre-pilot plan (6.25 FPS, a different 768-dim backbone)
      was considered and explicitly rejected - see VISUAL_* constants' comment.
    - NEW: visual_preprocess_frame() (framework-agnostic numpy resize/RGB conversion,
      testable without torch), load_visual_backbone() (torch/torchvision, confined to
      this one function), extract_visual_features_half() (one continuous sequential
      decode per half via OpenCV, batched through a feature_fn callable, never holds
      more than one batch of raw frames in memory - same "process raw video once"
      principle as N1's GSR arrays).
  0.3.3 (2026-09-22)
    - FIX: hf_check_dataset_access() only called dataset_info(), which checks whether the
      gated repo's metadata is visible - not whether files can actually be downloaded. Hit
      live: Cell 3 printed "HF dataset access OK", then Cell 11 failed to download all 16
      GSR files. Drive (gdown) failed first on every one with FileURLRetrievalError - very
      likely Drive's per-file "too many downloads" quota on these large, widely-shared GSR
      files (the exact failure mode this module's docstring already names). The intended
      Hugging Face fallback then also 403'd with GatedRepoError on every file, meaning the
      account does not actually have file-level access yet, despite the repo metadata being
      visible - most likely a gated dataset with a manual-approval queue, not just
      click-through terms. hf_check_dataset_access() now also does a metadata-only
      (no-download) HEAD-style check against one small known file (HF_ACCESS_PROBE_FILE =
      "mot/README.md") so this gap is caught honestly next time instead of reporting a
      false OK. This does not fix the underlying access gap itself - that needs the HF
      dataset access request to actually be approved, or the Drive quota to reset.
  0.3.2 (2026-09-22)
    - DECISION: match 132877 moved from a single excluded half (H1) to a full
      QUARANTINED_MATCHES entry. Context: Cell 6 raised "Halves missing from period XML"
      for 132877; a read-only diagnostic cell fetched and printed the raw
      tracker_box_metadata.xml and confirmed it has no <period> elements at all (for
      either half) - only <match>/<pitch>/<teams>/<players>. Reasoning: H1 was already
      unexplained (Gate E residual +12) and now the match has no period timing for
      either half; user decision (chat, 2026-09-22) was to quarantine the whole match
      now rather than carry H2 forward without period data. Alternative considered and
      rejected for now: derive H2 periods from GSR frame counts instead of the XML -
      not done here, left as a possible future explicit decision. Consequence: N1's
      usable dataset is 9 matches / 18 halves before per-half Gate E exclusions (was 9
      matches counting 132877 partially). EXCLUDED_HALVES keeps the original
      132877_H1 entry as the finding that came first; it is now superseded by this
      match-level entry, not removed (never delete history).
  0.3.1 (2026-09-22)
    - FIX: seed_state()'s idempotency check compared the "seeded_by" field (which embeds
      COMMON_VERSION) as part of the content diff, so bumping the version alone made every
      already-written seed file look changed and raised on a fresh run. Real bug hit live
      on Drive going from 0.2.0 -> 0.3.0: gate_e_recorded.json flagged as "different content"
      with no actual content change. "seeded_by" and "seeded_at" are now both excluded from
      the comparison - only the recorded facts themselves (Gate E table, pilot reference,
      exclusions) determine whether a seed file is unchanged.
  0.3.0 (2026-09-22)
    - CHANGED: the SoccerTrack v2 Drive release inventory no longer matches the pilot's
      2026-08-20 snapshot (155 files). Verified by hand via the N1 diagnostic cells
      (manifest listing, read-only) before this change: two new components were added
      upstream - ball/ (20 files, one <match>_<half>_ball.npz per half) and mot/
      (21 files: 10 per-match <match>.txt, 10 per-match clips/<match>.mp4, 1 README.md).
      video_files dropped from 22 to 20; all 20 expected panorama halves (10 matches x
      2 halves, including both 132831 and 132877 halves) are present and unchanged -
      the missing 2 were extra "calibrated" video variants no longer shipped, not a
      loss of usable footage. New file-count baseline: RELEASE_INVENTORY_2026_09_22.
      PILOT_117093["inventory"] is left untouched as the historical pilot record;
      check_inventory() now checks against RELEASE_INVENTORY_2026_09_22 and reports
      the diff against the pilot snapshot for traceability, not as an error.
    - NEW: manifest_inventory() also counts ball_files (component "ball").
  0.2.0 (2026-09-22)
    - Fresh-Drive support: seed_state() writes the Gate E measurements, the pilot's
      reference numbers and the exclusion registry to the new Drive, each with its
      source. Nothing is assumed to exist on Drive beforehand.
    - FIX: require_drive() - writes refuse to run unless /content/drive is a real mount.
    - FIX: cleanup can no longer delete a file the current unit is using (pin/release).
    - FIX: BAS lookup uses the exact pilot filename {m}_12_class_events.json.
    - NEW: tracker_box_metadata.xml period parser (pilot Section 15), BAS parser,
      build_windows() ported from pilot Sections 17-18, pilot regression check,
      GSR half -> compact arrays (single streaming pass), 132877 H1 diagnostics.
    - CHANGED: alignment table built from the Gate E recorded table + XML period
      frame counts (v0.1.0 read a Gate E results file that the new Drive does not have).
    - REMOVED: load_gate_e_rows() (no Gate E file on the new Drive; use load_seed())
      and window_is_valid() (replaced by build_windows() flags). video_frame_at() and
      gsr_frame_at() kept (gsr_frame_at now takes only t_sec; GSR fps is 25 by rule).
    - CHANGED: the video-coverage bound applies to the OBSERVATION interval (the only
      part that needs video frames). v0.1.0 applied it to observation + future.
      Selectable via VIDEO_BOUND; windows.parquet keeps every period-valid window
      with flags, so the pilot's sample IDs stay stable.
  0.1.0 (2026-09-22) - initial version (runtime/shadowing guards, HF login, disk
      cleanup, Checkpoint, manifest + fetch, probes, alignment from Gate E file).
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

COMMON_VERSION = "0.4.0"

# ----------------------------------------------------------------------------
# 1. Paths and constants
# ----------------------------------------------------------------------------
DRIVE_URL = "https://drive.google.com/drive/folders/1N2Qx2qkFgRtpbHitl2Vh6sLVYGgqkWwn"
HF_REPO_ID = "atomscott/soccertrack-v2"
HF_SECRET_NAME = "HF_TOKEN"          # Colab secret name (key icon in the left sidebar)
HF_ACCESS_PROBE_FILE = "mot/README.md"   # small, confirmed to exist - used for a real
                                          # file-level access check (see hf_check_dataset_access)

DRIVE_MOUNT = Path("/content/drive")
THESIS_ROOT = Path("/content/drive/MyDrive/Thesis_Project")
STATE_DIR = THESIS_ROOT / "research_state"
SEED_DIR = STATE_DIR / "seed"
CODE_DIR = THESIS_ROOT / "code"
ARTIFACT_ROOT = THESIS_ROOT / "artifacts"
N1_DIR = ARTIFACT_ROOT / "n1"
N2_DIR = ARTIFACT_ROOT / "n2"
DIAG_DIR = ARTIFACT_ROOT / "diagnostics"
RUN_LOG = ARTIFACT_ROOT / "run_log.jsonl"
MANIFEST_CACHE = ARTIFACT_ROOT / "manifest_cache.json"

CONTENT_ROOT = Path("/content")                   # Colab local disk (ephemeral)
LOCAL_DATA = Path("/content/soccertrack_v2")      # scratch only - all re-downloadable
LOCAL_TMP = Path("/content/_baa_tmp")             # staging for atomic Drive writes
MIN_FREE_GB = 15.0                                # GSR JSON ~2.8 GB/half; videos ~3.4 GB/half

HALVES = (1, 2)
HALF_SUFFIX = {1: "1st", 2: "2nd"}
PERIOD_NAME_TO_HALF = {"FIRST_HALF": 1, "SECOND_HALF": 2}
ALL_MATCHES = ("117092", "117093", "118575", "118576", "118577",
               "118578", "128057", "128058", "132831", "132877")

# Task definition (SoccerNet 2026 BAA: 30 s observed, 5 s anticipated) and the
# pilot's window rules (soccertrack_v2_feasibility_01.py, Sections 17-18).
FPS = 25.0
FRAME_MS = 1000.0 / FPS
OBS_MS = 30_000
ANT_MS = 5_000
STRIDE_MS = 5_000
GRID_FPS = 5.0                    # provisional feasibility rate, not yet locked
VIDEO_BOUND = "observation"       # "observation" | "observation+future" | "none"

# N2 visual-feature architecture, locked 2026-09-22 (decision, chat): matches the
# executed feasibility pilot's real measured result exactly ((150, 512) feature matrix
# at a 5 FPS grid) and stays consistent with GRID_FPS above, which N1's already-built,
# checkpointed windows used for their video_ok flags. An older, pre-pilot, never-executed
# plan (6.25 FPS, a different 768-dim backbone) was explicitly considered and rejected.
VISUAL_FPS = 5.0
VISUAL_BACKBONE = "resnet18"
VISUAL_DIM = 512
VISUAL_DTYPE = "float16"
VISUAL_INPUT_HEIGHT = 224          # resize height only; panoramic aspect ratio kept (no crop)
VISUAL_IMAGENET_MEAN = (0.485, 0.456, 0.406)
VISUAL_IMAGENET_STD = (0.229, 0.224, 0.225)

# Classes. The 10-class view is the pilot's PROVISIONAL compatibility view, not a
# final thesis class policy (Feasibility_Report_main.pdf, Section 3.3).
SOCCERTRACK_12_CLASSES = ["PASS", "DRIVE", "HEADER", "HIGH PASS", "OUT", "CROSS",
                          "THROW IN", "SHOT", "BALL PLAYER BLOCK",
                          "PLAYER SUCCESSFUL TACKLE", "FREE KICK", "GOAL"]
BAA_EXCLUDED_CLASSES = {"FREE KICK", "GOAL"}
BAA_10_CLASSES = [c for c in SOCCERTRACK_12_CLASSES if c not in BAA_EXCLUDED_CLASSES]
BAA_CLASS_TO_INDEX = {c: i for i, c in enumerate(BAA_10_CLASSES)}

TACTICAL_ROLES = {"player", "goalkeeper"}
ROLE_CODE = {"player": 0, "goalkeeper": 1}
TEAM_CODE = {"left": 0, "right": 1}

# Hard exclusions. Reasons are written into every output that drops them.
QUARANTINED_MATCHES = {
    "132831": "QUARANTINED: upstream calibration defect (swapped keypoints, "
              "RMS ~1260.95px shipped vs ~18.07px corrected); GSR not regenerated. "
              "Source: github.com/AtomScott/SoccerTrack-v2/data_corrections",
    "132877": "QUARANTINED 2026-09-22 (decision, common.py v0.3.2): tracker_box_metadata.xml "
              "has zero <period> elements for either half - confirmed by hand via N1 Cell 6 "
              "ERROR + a diagnostic cell (fetched the raw XML, printed it in full, grepped for "
              "'period' case-insensitively: no matches). The file has <match>/<pitch>/<teams>/"
              "<players> only. This is on top of the already-unexplained H1 Gate E residual "
              "(+12 frames, fits neither the PTS-origin nor tail-loss cluster). Decision: "
              "quarantine the whole match rather than try to carry H2 without period timing. "
              "Alternative considered: derive periods for H2 from GSR frame counts instead of "
              "the XML - rejected for now as unverified; revisit only as an explicit decision.",
}
EXCLUDED_HALVES = {
    ("132877", 1): "EXCLUDED 2026-09-22: Gate E residual +12 frames fits neither "
                   "alignment cluster; unexplained. Lift only by an explicit decision "
                   "after diagnose_half() output has been reviewed. Superseded by the "
                   "match-level QUARANTINED_MATCHES entry added the same day once the "
                   "missing period XML was also confirmed - kept here as the original "
                   "per-half finding that came first.",
}

# ----------------------------------------------------------------------------
# 1b. Recorded facts seeded into the fresh Drive (sources stated per item)
# ----------------------------------------------------------------------------
# Gate E final table, all 10 matches / 20 halves, as printed at the end of the
# Gate E sweep (claude.ai chat "Gate H compute feasibility probe", 2026-09-17/19).
# frame_count_diff = decoded video frames - GSR images; first_pts = first decoded
# frame PTS in seconds. Per-half absolute frame counts were NOT in that table.
GATE_E_RECORDED = [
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
GATE_E_SOURCE = ("Gate E sweep final table (frame_diff, first_pts), transcribed from the "
                 "Gate E chat 2026-09-17/19; counts cross-checked against the "
                 "consolidated feasibility report (14/20 PTS 1 s, 10 tail loss, 9 residual "
                 "~0, 1 unexplained).")

# Counts stated in the consolidated Gate H / Gate E report (2026-09-17).
EXPECTED_GATE_E_20 = {"halves": 20, "pts_1s": 14, "tail_loss": 10,
                      "residual_zero": 9, "unexplained": 1}

# Pilot reference values for match 117093 (soccertrack_v2_feasibility_01.py and
# Feasibility_Report_main.pdf). Used as regression targets, never as inputs.
PILOT_117093 = {
    "source": "soccertrack_v2_feasibility_01.py (Sections 2, 4, 12, 17-18, 21) and "
              "Feasibility_Report_main.pdf (2026-08-20)",
    "inventory": {"files": 155, "video_files": 22, "gsr_files": 20,
                  "bas_files": 11, "raw_files": 102},   # bas_files includes a .DS_Store
    "sha256": {
        "bas/117093/117093_12_class_events.json":
            "0ec47b4467655fc4abcfd5e2debf38440905da08a28b23758308aa673056765e",
        "gsr/117093/117093_1st.json":
            "c487f9917fc7906cf16317cda559bb6e92037f445b33f9734b341c67e9e6650e",
        "gsr/117093/117093_2nd.json":
            "3a9268d3d77e435c398960850e80dafa1c5910e9ed843eb1901490b966fcb529",
    },
    "bas_events": 2252,
    "bas_bytes": 417105,
    "gsr_frames": {"1": 67650, "2": 70475},
    "period_ms": {"1": [0, 2705960], "2": [2699967, 5518927]},
    "video_decoded_frames_h1": 67625,
    "windows_total": 1092, "windows_h1": 535, "windows_h2": 557,
    "target_groups": {"0 actions": 233, "1 action": 144, "2+ actions": 715},
    "baa_targets": 2197,
    "uncovered_eligible": 33,
    "sample_117093_H1_0006": {"obs_ms": [30000, 60000], "future_ms": [60000, 65000],
                              "gsr_frames": 750, "entities": 22},
}

# Current SoccerTrack v2 Drive release inventory, confirmed 2026-09-22 by hand via the
# N1 diagnostic cells (read-only manifest listing) after check_inventory() first flagged
# a mismatch against PILOT_117093["inventory"] (155 files, 2026-08-20 snapshot). The
# pilot's dict is kept as-is above; this is a separate, dated baseline. See CHANGELOG 0.3.0.
RELEASE_INVENTORY_2026_09_22 = {
    "source": "N1 diagnostic cells, manifest listing inspected by hand, 2026-09-22",
    "files": 194, "video_files": 20, "gsr_files": 20, "bas_files": 11,
    "raw_files": 102, "mot_files": 21, "ball_files": 20,
}

PTS_TOL_SEC = 1.5 / 25.0          # ~1 frame of jitter, same tolerance Gate E used
RESIDUAL_ZERO_TOL = 2             # frames; Gate E near-zero cluster sat within +/-1
TAIL_LOSS_BAND = (-275, -225)     # frames; Gate E cluster ~ -250 (~10 s at 25 fps)


# ----------------------------------------------------------------------------
# 2. Identity, logging, environment
# ----------------------------------------------------------------------------
def _file_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


sha256_file = _file_sha256
COMMON_SHA256 = _file_sha256(Path(__file__))


def now_utc() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def print_banner() -> None:
    print(f"common.py v{COMMON_VERSION}  sha256={COMMON_SHA256[:12]}  loaded from {__file__}")


def environment_snapshot() -> dict:
    import importlib.metadata as md
    pkgs = {}
    for name in ("numpy", "pandas", "pyarrow", "gdown", "ijson", "huggingface_hub",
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
    return {"python": sys.version.split()[0], "packages": pkgs, "ijson_backend": backend,
            "common_version": COMMON_VERSION, "common_sha256": COMMON_SHA256}


# ----------------------------------------------------------------------------
# 3. Guards: Drive mount, runtime type, function shadowing
# ----------------------------------------------------------------------------
def require_drive() -> None:
    """Refuse to write anything unless Google Drive is really mounted. If the mount
    failed, /content/drive/MyDrive would be an ordinary local folder and every
    checkpoint would vanish with the runtime."""
    if not (os.path.ismount(str(DRIVE_MOUNT)) and (DRIVE_MOUNT / "MyDrive").is_dir()):
        raise RuntimeError("Google Drive is not mounted at /content/drive. Run "
                           "drive.mount('/content/drive') first - refusing to write state "
                           "to the ephemeral local disk.")


def ensure_dirs() -> None:
    require_drive()
    for d in (STATE_DIR, SEED_DIR, CODE_DIR, ARTIFACT_ROOT, N1_DIR, N2_DIR, DIAG_DIR):
        d.mkdir(parents=True, exist_ok=True)
    for d in (LOCAL_DATA, LOCAL_TMP):
        d.mkdir(parents=True, exist_ok=True)


def log_event(stage: str, event: str, **fields) -> None:
    """Append one line to the Drive run log. Every entry carries the common.py hash,
    so any output can be traced to the exact code that produced it."""
    require_drive()
    RUN_LOG.parent.mkdir(parents=True, exist_ok=True)
    rec = {"ts": now_utc(), "stage": stage, "event": event,
           "common_version": COMMON_VERSION, "common_sha256": COMMON_SHA256, **fields}
    with RUN_LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps(rec, default=str) + "\n")


def has_gpu() -> bool:
    if shutil.which("nvidia-smi") is None:
        return False
    r = subprocess.run(["nvidia-smi", "-L"], capture_output=True, text=True)
    return r.returncode == 0 and "GPU" in r.stdout


def require_runtime(kind: str) -> None:
    """kind='cpu' for N1/N4, 'gpu' for N2/N3. Raises instead of warning: a wrong
    runtime either burns compute units or makes training impossibly slow."""
    gpu = has_gpu()
    if kind == "cpu" and gpu:
        raise RuntimeError("GPU runtime attached to a CPU-only notebook. Switch to CPU "
                           "(Runtime > Change runtime type) - this stage costs 0 units on CPU.")
    if kind == "gpu" and not gpu:
        raise RuntimeError("This notebook needs a GPU runtime and none is attached.")
    print(f"Runtime OK: {'GPU' if gpu else 'CPU'} (required: {kind.upper()})")


def assert_no_shadowing(namespace: dict) -> None:
    """Call at the top of every loop cell with globals(). Raises if the notebook
    defines a function with the same name as one in common.py, or holds a stale
    copy from before an importlib.reload - the exact Gate E failure."""
    me = sys.modules[__name__]
    clashes = [n for n in _PUBLIC_FUNCTIONS
               if n in namespace and namespace[n] is not getattr(me, n)]
    if clashes:
        raise RuntimeError(f"Notebook shadows common.py functions: {clashes}. Delete the "
                           "local definitions and call them as C.<name> instead.")
    print("Shadowing check OK: no local copies of common.py functions.")


# ----------------------------------------------------------------------------
# 4. Hugging Face auth (token file is never deleted by this module)
# ----------------------------------------------------------------------------
def _hf_paths():
    try:
        from huggingface_hub import constants
        return Path(constants.HF_TOKEN_PATH), Path(constants.HF_HUB_CACHE)
    except Exception:  # noqa: BLE001
        home = Path(os.environ.get("HF_HOME", Path.home() / ".cache" / "huggingface"))
        return home / "token", home / "hub"


def hf_login(interactive_fallback: bool = True) -> str | None:
    """Log in from the Colab secret HF_TOKEN; fall back to the interactive prompt.
    Prints the account name only - never the token. The account must also have
    accepted the gated dataset's terms on huggingface.co, or downloads return 401."""
    from huggingface_hub import login, whoami
    token = None
    try:
        from google.colab import userdata
        token = userdata.get(HF_SECRET_NAME)
    except Exception as exc:  # noqa: BLE001 - secret missing or notebook access off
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


def hf_check_dataset_access() -> bool:
    """Confirms the logged-in account can actually DOWNLOAD files from the gated repo,
    not just see its metadata. dataset_info() succeeding is not enough - hit live
    2026-09-22: it printed OK here, then every real GSR download later 403'd with
    GatedRepoError. Fixed by also HEAD-checking one small known file (no download)."""
    from huggingface_hub import HfApi, hf_hub_url, get_hf_file_metadata
    try:
        HfApi().dataset_info(HF_REPO_ID)
    except Exception as exc:  # noqa: BLE001
        print(f"HF dataset access FAILED ({type(exc).__name__}): repo metadata not visible. "
              f"Open https://huggingface.co/datasets/{HF_REPO_ID} while logged in and accept "
              "the access terms. Drive downloads still work without this.")
        return False
    try:
        url = hf_hub_url(HF_REPO_ID, HF_ACCESS_PROBE_FILE, repo_type="dataset")
        get_hf_file_metadata(url)
        print(f"HF dataset access OK: {HF_REPO_ID} (file-level access confirmed via "
              f"{HF_ACCESS_PROBE_FILE})")
        return True
    except Exception as exc:  # noqa: BLE001
        print(f"HF dataset access FAILED AT FILE LEVEL ({type(exc).__name__}): repo metadata is "
              f"visible but downloading a file is refused. This usually means a gated dataset with "
              f"a manual-approval queue, not just click-through terms - open "
              f"https://huggingface.co/datasets/{HF_REPO_ID} and check the access-request status "
              "(may say 'pending'). Drive downloads still work without this, but the HF fallback "
              "will 403 until access is actually granted.")
        return False


def ensure_hf_login() -> None:
    from huggingface_hub import get_token
    if get_token() is None:
        print("HF token missing - logging in again.")
        hf_login()


# ----------------------------------------------------------------------------
# 5. Disk management (local scratch only). Files in use are pinned.
# ----------------------------------------------------------------------------
_PINNED: set = set()


def pin(*paths) -> None:
    """Protect files the current unit still needs from safe_cleanup()."""
    for p in paths:
        _PINNED.add(Path(p).resolve())


def pinned() -> list:
    return sorted(str(p) for p in _PINNED)


def disk_free_gb(path: str | Path | None = None) -> float:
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
           "scratch_gb": round(_tree_bytes(LOCAL_DATA) / 1e9, 2),
           "pinned_files": len(_PINNED)}
    print(f"Disk: {rep['free_gb']} GB free of {rep['total_gb']} GB | "
          f"scratch data: {rep['scratch_gb']} GB | pinned: {rep['pinned_files']}")
    return rep


def _rm(path: Path) -> int:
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
    """Free local disk. Deletes: unpinned scratch files under LOCAL_DATA and LOCAL_TMP,
    the HF *blob* cache, and pip's cache. Never touches Drive, never touches a pinned
    file, and never touches the HF token file (Gate E lost its login exactly this way)."""
    token_path, hub_cache = _hf_paths()
    had_token = token_path.exists()
    freed = 0
    for root in (LOCAL_DATA, LOCAL_TMP):
        if not root.exists():
            continue
        for p in sorted(root.rglob("*"), key=lambda x: len(x.parts), reverse=True):
            if p.is_file() and p.resolve() not in _PINNED:
                freed += _rm(p)
    # never glob /content itself - it contains the mounted Drive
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
        raise RuntimeError(f"Still under {min_gb} GB free after cleanup (pinned: "
                           f"{pinned()}). Stop and check what is occupying /content.")


def release(*paths) -> float:
    """Delete local raw files of a unit and unpin them. Call in `finally:` - raws are
    re-downloadable, and derived outputs are already on Drive (or the unit retries)."""
    freed = 0
    for p in paths:
        p = Path(p)
        _assert_scratch(p)
        _PINNED.discard(p.resolve())
        freed += _rm(p)
    return freed / 1e9


def release_after_persist(local_paths, proof_paths) -> None:
    """Success-path variant: refuse to delete raws unless every derived output exists
    on Drive and is non-empty."""
    missing = [str(p) for p in proof_paths if not (Path(p).exists() and Path(p).stat().st_size > 0)]
    if missing:
        raise RuntimeError(f"Refusing to delete raw data: outputs not persisted: {missing}")
    gb = release(*local_paths)
    print(f"Released {gb:.2f} GB of raw scratch data (outputs verified on Drive).")


# ----------------------------------------------------------------------------
# 6. Atomic writes to Drive + checkpoint contract
# ----------------------------------------------------------------------------
def _atomic_write_bytes(dest: Path, writer) -> Path:
    """writer(tmp_path) produces the file; it is then moved into place on Drive and
    its size verified. A session drop mid-write leaves only a *.tmp file behind."""
    require_drive()
    dest = Path(dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_name(dest.name + ".tmp")
    writer(tmp)
    size = tmp.stat().st_size
    if size == 0:
        tmp.unlink(missing_ok=True)
        raise RuntimeError(f"Refusing to write an empty file: {dest}")
    os.replace(tmp, dest)
    if not dest.exists() or dest.stat().st_size != size:
        raise RuntimeError(f"Write verification failed for {dest}")
    return dest


def save_json(obj, dest) -> Path:
    def w(tmp):
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(obj, f, indent=2, default=str)
    return _atomic_write_bytes(dest, w)


def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_table(df, dest_stem) -> tuple:
    """Parquet (for code) + CSV (for eyes), both atomic. dest_stem has no suffix."""
    dest_stem = Path(dest_stem)
    pq = _atomic_write_bytes(dest_stem.with_suffix(".parquet"),
                             lambda tmp: df.to_parquet(tmp, index=False))
    csv = _atomic_write_bytes(dest_stem.with_suffix(".csv"),
                              lambda tmp: df.to_csv(tmp, index=False))
    return pq, csv


def save_npz(dest, **arrays) -> Path:
    """Compressed npz. Staged on local disk first (np.savez appends .npz to names)."""
    import numpy as np
    LOCAL_TMP.mkdir(parents=True, exist_ok=True)
    local = LOCAL_TMP / (Path(dest).stem + ".npz")
    np.savez_compressed(local, **arrays)

    def w(tmp):
        shutil.copyfile(local, tmp)
    out = _atomic_write_bytes(dest, w)
    local.unlink(missing_ok=True)
    return out


class Checkpoint:
    """JSON list of row dicts on Drive, one row per work unit.

    The five rules (each one a bug that occurred in Gate E):
      1. record() after EVERY unit, never only at the end.
      2. done() re-reads the file on every call, so no in-memory skip-set goes stale.
      3. Only status == "OK" counts as done; ERROR rows retry on the next pass.
      4. Raw inputs are deleted in `finally:` via release(), not on the success path only.
      5. Cleanup never deletes a whole cache directory (credentials live there).
    record() writes atomically, so a session drop mid-write can't corrupt finished work.
    Duplicate rows for a key collapse to the best one (latest OK, else latest)."""

    def __init__(self, path: str | Path, key_fields=("match_id", "half")):
        self.path = Path(path)
        self.key_fields = tuple(key_fields)

    def key(self, row: dict) -> tuple:
        return tuple(str(row[k]) for k in self.key_fields)

    def _read_raw(self) -> list:
        if not self.path.exists():
            return []
        with self.path.open("r", encoding="utf-8") as f:
            return json.load(f)

    def rows(self) -> list:
        best = {}
        for r in self._read_raw():
            k = self.key(r)
            cur = best.get(k)
            if cur is None or r.get("status") == "OK" or cur.get("status") != "OK":
                best[k] = r
        return list(best.values())

    def done(self) -> set:
        return {self.key(r) for r in self.rows() if r.get("status") == "OK"}

    def is_done(self, **key_values) -> bool:
        return tuple(str(key_values[k]) for k in self.key_fields) in self.done()

    def get(self, **key_values) -> dict | None:
        want = tuple(str(key_values[k]) for k in self.key_fields)
        for r in self.rows():
            if self.key(r) == want and r.get("status") == "OK":
                return r
        return None

    def record(self, row: dict) -> None:
        row = {**row, "recorded_at": now_utc(), "common_sha256": COMMON_SHA256[:12]}
        save_json(self._read_raw() + [row], self.path)

    def summary(self) -> dict:
        out = {}
        for r in self.rows():
            out[r.get("status", "UNKNOWN")] = out.get(r.get("status", "UNKNOWN"), 0) + 1
        return out


# ----------------------------------------------------------------------------
# 7. Seed state for a fresh Drive (idempotent; never overwrites a different file)
# ----------------------------------------------------------------------------
def _seed_payloads() -> dict:
    gate_e_rows = [{"match_id": m, "half": h, "frame_count_diff": fd,
                    "first_pts_seconds": pts, "status": "OK"}
                   for (m, h, fd, pts) in GATE_E_RECORDED]
    return {
        "gate_e_recorded.json": {
            "source": GATE_E_SOURCE,
            "fields": {"frame_count_diff": "decoded video frames - GSR images",
                       "first_pts_seconds": "PTS of first decoded video frame (s)"},
            "not_recorded": "absolute per-half GSR/video frame counts (derived in N1 from "
                            "tracker_box_metadata.xml and cross-checked against GSR)",
            "expected_counts": EXPECTED_GATE_E_20,
            "rows": gate_e_rows,
        },
        "pilot_reference_117093.json": PILOT_117093,
        "exclusions.json": {
            "quarantined_matches": QUARANTINED_MATCHES,
            "excluded_halves": {f"{m}_H{h}": r for (m, h), r in EXCLUDED_HALVES.items()},
        },
    }


def seed_state() -> dict:
    """Write the recorded facts this project needs into the new Drive. Existing
    identical files are left alone; an existing *different* file raises (a changed
    seed must be a visible decision, not a silent overwrite)."""
    require_drive()
    SEED_DIR.mkdir(parents=True, exist_ok=True)
    status = {}
    meta_fields = ("seeded_at", "seeded_by")   # metadata, not content - excluded from the diff
    for name, payload in _seed_payloads().items():
        dest = SEED_DIR / name
        body = {"seeded_by": f"common.py v{COMMON_VERSION}", **payload}
        if dest.exists():
            current = load_json(dest)
            cmp_cur = {k: v for k, v in current.items() if k not in meta_fields}
            cmp_new = {k: v for k, v in json.loads(json.dumps(body, default=str)).items()
                       if k not in meta_fields}
            if cmp_cur != cmp_new:
                raise RuntimeError(f"Seed file {dest} exists with different content. "
                                   "Compare it with common.py before deciding which is right.")
            status[name] = "unchanged"
            continue
        save_json({**body, "seeded_at": now_utc()}, dest)
        status[name] = "written"
    print("Seed state:", status)
    log_event("seed", "seed_state", status=status)
    return status


def load_seed(name: str) -> dict:
    p = SEED_DIR / name
    if not p.exists():
        raise RuntimeError(f"Seed file missing: {p}. Run C.seed_state() first.")
    return load_json(p)


# ----------------------------------------------------------------------------
# 8. Manifest and downloads (Drive first, Hugging Face fallback)
# ----------------------------------------------------------------------------
def load_manifest(refresh: bool = False) -> list:
    """Folder listing via gdown, cached on Drive so repeated sessions don't hit the
    listing endpoint again."""
    if MANIFEST_CACHE.exists() and not refresh:
        return load_json(MANIFEST_CACHE)
    r = subprocess.run(["gdown", DRIVE_URL, "--folder", "--json", "--quiet"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError("Could not list the Drive folder: " + r.stderr[-500:])
    manifest = json.loads(r.stdout)
    save_json(manifest, MANIFEST_CACHE)
    log_event("manifest", "listed", files=len(manifest))
    return manifest


def manifest_inventory(manifest: list) -> dict:
    """Same counting rule as the pilot's Section 2 (component name in path parts)."""
    from pathlib import PurePosixPath
    counts = {"files": len(manifest)}
    for comp, key in (("videos", "video_files"), ("gsr", "gsr_files"),
                      ("bas", "bas_files"), ("raw", "raw_files"), ("mot", "mot_files"),
                      ("ball", "ball_files")):
        counts[key] = sum(1 for it in manifest if comp in PurePosixPath(it["path"]).parts)
    return counts


def check_inventory(manifest: list) -> list:
    """Compare the live listing with RELEASE_INVENTORY_2026_09_22 (the confirmed current
    baseline). Any further difference means the release changed again since that date -
    stop and look before continuing. The pilot's original 2026-08-20 snapshot is printed
    alongside purely for traceability; it is no longer the pass/fail reference (see
    CHANGELOG 0.3.0 for why: ball/ and mot/ were added upstream and 2 duplicate
    "calibrated" video files were removed - confirmed by hand, not a data loss)."""
    inv = manifest_inventory(manifest)
    problems = [f"{k}: now {inv.get(k)}, expected {v}"
                for k, v in RELEASE_INVENTORY_2026_09_22.items()
                if k != "source" and inv.get(k) != v]
    pilot_diff = {k: (inv.get(k), v) for k, v in PILOT_117093["inventory"].items()
                  if inv.get(k) != v}
    print("Inventory:", inv)
    if pilot_diff:
        print("Differs from the 2026-08-20 pilot snapshot (expected, see CHANGELOG 0.3.0):",
              pilot_diff)
    return problems


def manifest_item(manifest: list, match_id: str, kind: str, half: int | None = None) -> dict:
    """kind: 'gsr' | 'bas' | 'video'. Raises if zero or several files match, rather
    than silently picking one."""
    m = str(match_id)
    if kind == "gsr":
        hits = [it for it in manifest if it["path"] == f"gsr/{m}/{m}_{HALF_SUFFIX[half]}.json"]
    elif kind == "bas":
        hits = [it for it in manifest if it["path"] == f"bas/{m}/{m}_12_class_events.json"]
    elif kind == "video":
        hits = [it for it in manifest if it["path"].endswith(
            f"{m}_panorama_{HALF_SUFFIX[half]}_half.mp4") and "calibrated" not in it["path"]]
    else:
        raise ValueError(kind)
    if len(hits) != 1:
        near = [it["path"] for it in manifest if m in it["path"] and
                (kind in it["path"] or (kind == "video" and it["path"].endswith(".mp4")))]
        raise RuntimeError(f"{kind} {m} H{half}: expected 1 manifest entry, found "
                           f"{len(hits)}. Candidates: {near[:10]}")
    return hits[0]


def manifest_xml_items(manifest: list, match_id: str) -> list:
    m = str(match_id)
    hits = [it for it in manifest if m in it["path"] and "raw" in it["path"].split("/")
            and "tracker_box_metadata" in it["path"].lower() and it["path"].lower().endswith(".xml")]
    if not hits:
        raise RuntimeError(f"No tracker_box_metadata*.xml for {m} in manifest.")
    return hits


def local_path_for(item: dict) -> Path:
    return LOCAL_DATA / item["path"]


def fetch(item: dict, min_free_gb: float = MIN_FREE_GB, verify_sha256: str | None = None) -> Path:
    """Download one source file to local scratch and pin it. Reuses a complete local
    copy. Drive (gdown) first; on any failure, the gated HF mirror, downloaded straight
    into place (no cache-then-copy, which doubled disk use in Gate E)."""
    import gdown
    dest = local_path_for(item)
    if not (dest.exists() and dest.stat().st_size > 0):
        ensure_free_space(min_free_gb)
        dest.parent.mkdir(parents=True, exist_ok=True)
        part = dest.with_name(dest.name + ".part")
        source = "drive"
        try:
            gdown.download(url=item["url"], output=str(part), quiet=False)
            if not (part.exists() and part.stat().st_size > 0):
                raise RuntimeError("gdown returned without a file")
            os.replace(part, dest)
        except Exception as exc:  # noqa: BLE001
            part.unlink(missing_ok=True)
            print(f"Drive failed ({type(exc).__name__}) - Hugging Face fallback for {item['path']}")
            log_event("fetch", "drive_failed", path=item["path"], error=f"{type(exc).__name__}: {exc}")
            ensure_hf_login()
            from huggingface_hub import hf_hub_download
            got = Path(hf_hub_download(repo_id=HF_REPO_ID, repo_type="dataset",
                                       filename=item["path"], local_dir=str(LOCAL_DATA)))
            if got.resolve() != dest.resolve():
                os.replace(got, dest)
            source = "huggingface"
        log_event("fetch", "ok", path=item["path"], source=source, bytes=dest.stat().st_size)
    pin(dest)
    if verify_sha256:
        got_hash = _file_sha256(dest)
        if got_hash != verify_sha256:
            raise RuntimeError(f"SHA256 mismatch for {item['path']}: {got_hash} != "
                               f"{verify_sha256}. The dataset release may have changed.")
        print(f"SHA256 OK: {item['path']}")
    return dest


# ----------------------------------------------------------------------------
# 9. Probes (logic proven in the pilot and Gate E)
# ----------------------------------------------------------------------------
def image_id_to_local_frame(image_id) -> int:
    """Pilot Section 10: local_frame = int(last 6 digits of image_id) - 1."""
    return int(str(image_id)[-6:]) - 1


def get_gsr_summary(path) -> dict:
    """One streaming pass over `images`: count, fps, first/last image, and a
    continuity check of the pilot's image_id rule (no gaps, no duplicates)."""
    import ijson
    path = Path(path)
    with path.open("rb") as f:
        info = next(ijson.items(f, "info"))
    first_image = last_image = None
    n = gaps = dupes = 0
    prev = None
    with path.open("rb") as f:
        for image in ijson.items(f, "images.item"):
            lf = image_id_to_local_frame(image["image_id"])
            if first_image is None:
                first_image = image
            elif lf == prev:
                dupes += 1
            elif lf != prev + 1:
                gaps += 1
            prev = lf
            last_image = image
            n += 1
    fps = float(info["frame_rate"])
    return {"fps": fps, "image_count": n, "duration_seconds": n / fps,
            "first_image": first_image, "last_image": last_image,
            "first_image_id": int(first_image["image_id"]),
            "first_local_frame": image_id_to_local_frame(first_image["image_id"]),
            "last_local_frame": image_id_to_local_frame(last_image["image_id"]),
            "image_id_gaps": gaps, "image_id_duplicates": dupes,
            "seq_length": info.get("seq_length")}


def ffprobe_video(video_path) -> dict:
    cmd = ["ffprobe", "-v", "error", "-select_streams", "v:0",
           "-show_entries", "stream=width,height,avg_frame_rate,nb_frames,start_time",
           "-show_entries", "format=duration,start_time", "-of", "json", str(video_path)]
    probe = json.loads(subprocess.run(cmd, capture_output=True, text=True, check=True).stdout)
    s = probe["streams"][0]
    fr = s.get("avg_frame_rate")
    fmt = probe.get("format", {})
    return {"fps": float(Fraction(fr)) if fr not in (None, "", "0/0") else None,
            "width": int(s["width"]), "height": int(s["height"]),
            "nb_frames_metadata": int(s["nb_frames"]) if s.get("nb_frames") not in (None, "", "N/A") else None,
            "duration_sec": float(fmt.get("duration", "nan")),
            "format_start_time": float(fmt.get("start_time", "nan"))}


def decoded_frame_pts(video_path):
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


def pts_report(pts, fps: float = FPS) -> dict:
    """Frame-timing audit of a decoded PTS array."""
    import numpy as np
    d = np.diff(pts)
    step = 1.0 / fps
    gaps = np.where(d > 1.5 * step)[0]
    dup = np.where(d < 0.5 * step)[0]
    cfr_expected = int(round((pts[-1] - pts[0]) * fps)) + 1
    return {"n": int(len(pts)), "first": float(pts[0]), "last": float(pts[-1]),
            "median_delta": float(np.median(d)), "min_delta": float(d.min()),
            "max_delta": float(d.max()),
            "n_gaps": int(len(gaps)),
            "gaps": [{"after_frame": int(i), "pts": float(pts[i]), "delta": float(d[i]),
                      "missing_frames": int(round(d[i] * fps)) - 1} for i in gaps[:50]],
            "n_short_or_backward": int(len(dup)),
            "short_or_backward": [{"after_frame": int(i), "pts": float(pts[i]),
                                   "delta": float(d[i])} for i in dup[:50]],
            "cfr_expected_frames": cfr_expected,
            "extra_frames_vs_cfr": int(len(pts) - cfr_expected)}


# ----------------------------------------------------------------------------
# 10. Period metadata (tracker_box_metadata.xml, pilot Sections 13-15)
# ----------------------------------------------------------------------------
def parse_period_xml(xml_paths) -> dict:
    """Returns {half: {frame_start, frame_end, match_time_start, match_time_end,
    xml_frames}}. Raises if a half is missing or appears twice with different values."""
    import xml.etree.ElementTree as ET
    periods = {}
    for p in xml_paths:
        for el in ET.parse(p).getroot().iter():
            if el.tag.split("}")[-1] != "period":
                continue
            half = PERIOD_NAME_TO_HALF.get(el.attrib.get("period"))
            if half is None:
                continue
            rec = {"frame_start": int(float(el.attrib["frameStart"])),
                   "frame_end": int(float(el.attrib["frameEnd"])),
                   "match_time_start": int(float(el.attrib["matchTimeStart"])),
                   "match_time_end": int(float(el.attrib["matchTimeEnd"]))}
            rec["xml_frames"] = rec["frame_end"] - rec["frame_start"] + 1
            if half in periods and periods[half] != rec:
                raise RuntimeError(f"Conflicting period records for half {half} in {xml_paths}")
            periods[half] = rec
    missing = [h for h in HALVES if h not in periods]
    if missing:
        raise RuntimeError(f"Halves missing from period XML: {missing}")
    for h, rec in periods.items():
        span_frames = (rec["match_time_end"] - rec["match_time_start"]) / FRAME_MS
        rec["timing_consistent"] = abs(span_frames - (rec["xml_frames"] - 1)) < 1e-3
    return periods


# ----------------------------------------------------------------------------
# 11. BAS (pilot Sections 7-9, 17)
# ----------------------------------------------------------------------------
def get_event_half(event) -> int | None:
    gt = str(event.get("gameTime", ""))
    if " - " not in gt:
        return None
    try:
        return int(gt.split(" - ", 1)[0])
    except ValueError:
        return None


def load_bas(path):
    """BAS events as a DataFrame. position is ABSOLUTE match time in ms (the second
    half does not restart at zero - pilot Section 9)."""
    import pandas as pd
    bas = load_json(path)
    recs = []
    for e in bas["actions"]:
        h = get_event_half(e)
        if h not in HALVES:
            continue
        recs.append({"half": h, "position_ms": int(e["position"]), "gameTime": e.get("gameTime"),
                     "label": e.get("label"), "team": e.get("team"),
                     "player_id": str(e.get("player_id"))})
    df = pd.DataFrame(recs)
    return df, {"match_id": str(bas.get("match_id")), "fps": bas.get("fps"),
                "n_actions": len(bas["actions"]), "n_in_halves": len(df)}


# ----------------------------------------------------------------------------
# 12. Per-half alignment (replaces the old universal 1-second rule)
# ----------------------------------------------------------------------------
def classify_alignment(frame_count_diff: int, first_pts: float, fps: float = FPS) -> dict:
    """Two-factor decomposition from Gate E.
    residual = frame_count_diff + round(first_pts * fps)
      ~0    -> video covers the whole half after the PTS shift
      ~-250 -> ~10 s of video missing at the tail
      else  -> UNEXPLAINED"""
    offset_frames = int(round(first_pts * fps))
    residual = int(frame_count_diff) + offset_frames
    if abs(first_pts - 1.0) <= PTS_TOL_SEC:
        pts_class = "PTS_1S"
    elif abs(first_pts) <= PTS_TOL_SEC:
        pts_class = "PTS_0S"
    else:
        pts_class = "PTS_OTHER"
    if abs(residual) <= RESIDUAL_ZERO_TOL:
        tail_class = "NONE"
    elif TAIL_LOSS_BAND[0] <= residual <= TAIL_LOSS_BAND[1]:
        tail_class = "TAIL_LOSS"
    else:
        tail_class = "UNEXPLAINED"
    return {"pts_offset_frames": offset_frames, "residual_frames": residual,
            "pts_class": pts_class, "tail_class": tail_class}


def exclusion_reason(match_id: str, half: int, cls: dict | None = None) -> str | None:
    if match_id in QUARANTINED_MATCHES:
        return QUARANTINED_MATCHES[match_id]
    if (match_id, half) in EXCLUDED_HALVES:
        return EXCLUDED_HALVES[(match_id, half)]
    if cls and (cls["pts_class"] == "PTS_OTHER" or cls["tail_class"] == "UNEXPLAINED"):
        return (f"UNCLASSIFIED ({cls['pts_class']}, residual {cls['residual_frames']}) - "
                "stop and review")
    return None


def build_alignment_table(gate_e_rows: list, periods_by_match: dict | None = None):
    """One row per (match, half) from the recorded Gate E values. If period metadata
    is given ({match_id: parse_period_xml(...)}), absolute bounds are added in
    half-local seconds (GSR local frame 0 = matchTimeStart = 0.0 s).

    Video frame j is at PTS first_pts + j/fps. This assumes constant frame rate with
    no internal gaps - true for 117093 H1 (pilot Section 21), NOT yet verified for
    other halves. N2 decodes the full PTS array per half and must confirm it."""
    import pandas as pd
    out = []
    for r in gate_e_rows:
        mid, half = str(r["match_id"]), int(r["half"])
        fd, pts0 = int(r["frame_count_diff"]), float(r["first_pts_seconds"])
        cls = classify_alignment(fd, pts0)
        row = {"match_id": mid, "half": half, "frame_count_diff": fd, "first_pts_sec": pts0,
               **cls, "tail_missing_sec": max(0.0, -cls["residual_frames"] / FPS)}
        if periods_by_match and mid in periods_by_match:
            p = periods_by_match[mid][half]
            gsr_frames = p["xml_frames"]
            video_frames = gsr_frames + fd
            row.update({
                "match_time_start_ms": p["match_time_start"],
                "match_time_end_ms": p["match_time_end"],
                "gsr_frames_xml": gsr_frames, "video_frames_derived": video_frames,
                "gsr_last_sec": (gsr_frames - 1) / FPS,
                "video_first_sec": pts0,
                "video_last_sec": pts0 + (video_frames - 1) / FPS,
                "period_timing_consistent": p["timing_consistent"],
            })
        reason = exclusion_reason(mid, half, cls)
        row.update({"usable": reason is None, "exclusion_reason": reason,
                    "source": "gate_e_recorded + tracker_box_metadata.xml",
                    "common_sha256": COMMON_SHA256[:12]})
        out.append(row)
    return pd.DataFrame(out).sort_values(["match_id", "half"]).reset_index(drop=True)


def validate_alignment_table(df) -> list:
    """Compare with the Gate E report. Returns problems; empty list = matches.
    Any problem = stop and ask before continuing."""
    problems = []
    if df.duplicated(["match_id", "half"]).any():
        problems.append("duplicate (match_id, half) rows")
    counts = {"halves": len(df),
              "pts_1s": int((df.pts_class == "PTS_1S").sum()),
              "tail_loss": int((df.tail_class == "TAIL_LOSS").sum()),
              "residual_zero": int((df.tail_class == "NONE").sum()),
              "unexplained": int(((df.tail_class == "UNEXPLAINED") |
                                  (df.pts_class == "PTS_OTHER")).sum())}
    for k, v in EXPECTED_GATE_E_20.items():
        if counts.get(k) != v:
            problems.append(f"{k}: got {counts.get(k)}, report says {v}")
    bad = df[(~df.usable) & df.exclusion_reason.str.startswith("UNCLASSIFIED", na=False)]
    for _, r in bad.iterrows():
        problems.append(f"{r.match_id} H{r.half} unclassified (residual {r.residual_frames}) "
                        "and not in EXCLUDED_HALVES")
    if "period_timing_consistent" in df.columns:
        for _, r in df[df.period_timing_consistent == False].iterrows():  # noqa: E712
            problems.append(f"{r.match_id} H{r.half}: XML matchTime span != frame span")
    print("Alignment counts:", counts)
    return problems


def check_pilot_periods(periods_117093: dict) -> list:
    problems = []
    for h in HALVES:
        p = periods_117093[h]
        exp_frames = PILOT_117093["gsr_frames"][str(h)]
        exp_ms = PILOT_117093["period_ms"][str(h)]
        if p["xml_frames"] != exp_frames:
            problems.append(f"117093 H{h}: XML frames {p['xml_frames']} != pilot {exp_frames}")
        if [p["match_time_start"], p["match_time_end"]] != exp_ms:
            problems.append(f"117093 H{h}: period ms {[p['match_time_start'], p['match_time_end']]}"
                            f" != pilot {exp_ms}")
    return problems


# ----------------------------------------------------------------------------
# 13. Windows (pilot Sections 17-18, plus the per-half video bound)
# ----------------------------------------------------------------------------
def local_ms_to_frame(local_ms: float) -> int:
    """Pilot rule: round-half-up at 40 ms per frame."""
    return int((local_ms + FRAME_MS / 2) // FRAME_MS)


def video_frame_at(t_sec: float, arow) -> int:
    """Source-video frame index for a half-local time, using this half's own PTS origin
    (constant-frame-rate assumption; see build_alignment_table)."""
    return int(round((t_sec - arow["first_pts_sec"]) * FPS))


def gsr_frame_at(t_sec: float) -> int:
    """GSR local frame for a half-local time (GSR local frame 0 = 0.0 s)."""
    return int(round(t_sec * FPS))


def _video_ok(obs_start_s, ref_s, fut_end_s, arow, bound: str) -> bool:
    if bound == "none":
        return True
    tol = 0.5 / FPS
    first, last = arow["video_first_sec"], arow["video_last_sec"]
    grid_last = ref_s - 1.0 / GRID_FPS          # last observation grid timestamp
    ok = obs_start_s >= first - tol and grid_last <= last + tol
    if bound == "observation+future":
        ok = ok and fut_end_s <= last + tol
    return bool(ok)


def build_windows(match_id: str, bas_df, periods: dict, arows: dict | None = None,
                  bound: str = VIDEO_BOUND):
    """Every period-valid reference time, numbered exactly as the pilot numbered them
    (so 117093_H1_0006 is still the pilot's sample). Flags per window:
      period_ok  - obs and future inside the half (pilot rule; always True here)
      video_ok   - observation grid covered by this half's video (per-half PTS + tail)
      half_usable- half not quarantined/excluded
      usable     - all three
    Targets: BAS actions with ref < position <= ref + 5 s, same half (pilot rule)."""
    import pandas as pd
    recs = []
    for half in HALVES:
        p = periods[half]
        start, end = p["match_time_start"], p["match_time_end"]
        arow = (arows or {}).get(half)
        reason = exclusion_reason(str(match_id), half)
        hb = bas_df[bas_df.half == half]
        ref, n = start + OBS_MS, 0
        while ref <= end - ANT_MS:
            if ref - OBS_MS >= start and ref + ANT_MS <= end:
                fut = hb[(hb.position_ms > ref) & (hb.position_ms <= ref + ANT_MS)]
                raw = [{"label": t.label, "player_id": t.player_id, "team": t.team,
                        "absolute_ms": int(t.position_ms),
                        "time_to_action_ms": int(t.position_ms - ref)} for t in fut.itertuples()]
                baa = [{**t, "class_index": BAA_CLASS_TO_INDEX[t["label"]],
                        "normalized_time": t["time_to_action_ms"] / ANT_MS}
                       for t in raw if t["label"] not in BAA_EXCLUDED_CLASSES
                       and t["label"] in BAA_CLASS_TO_INDEX]
                unknown = [t["label"] for t in raw if t["label"] not in SOCCERTRACK_12_CLASSES]
                obs_s, ref_s = (ref - OBS_MS - start) / 1000.0, (ref - start) / 1000.0
                fut_s = (ref + ANT_MS - start) / 1000.0
                v_ok = _video_ok(obs_s, ref_s, fut_s, arow, bound) if arow is not None else None
                recs.append({
                    "sample_id": f"{match_id}_H{half}_{n:04d}", "match_id": str(match_id),
                    "half": half, "reference_ms": ref,
                    "observation_start_ms": ref - OBS_MS, "future_end_ms": ref + ANT_MS,
                    "obs_start_local_s": obs_s, "reference_local_s": ref_s,
                    "observation_start_frame": local_ms_to_frame(ref - OBS_MS - start),
                    "observation_end_frame": local_ms_to_frame(ref - start),
                    "raw_action_count": len(raw), "baa_action_count": len(baa),
                    "raw_targets": json.dumps(raw), "baa_targets": json.dumps(baa),
                    "unknown_labels": json.dumps(unknown),
                    "period_ok": True, "video_ok": v_ok, "video_bound": bound,
                    "half_usable": reason is None, "exclusion_reason": reason,
                })
                n += 1
            ref += STRIDE_MS
    df = pd.DataFrame(recs)
    df["usable"] = df.period_ok & df.half_usable & (df.video_ok.fillna(False).astype(bool))
    return df


def window_stats(win_df, bas_df) -> dict:
    """The pilot's benchmark summary numbers, computed the same way."""
    import pandas as pd
    grp = win_df.baa_action_count.map(lambda c: "0 actions" if c == 0 else
                                      ("1 action" if c == 1 else "2+ actions"))
    covered, assign = set(), {}
    for s in win_df.itertuples():
        for t in json.loads(s.baa_targets):
            k = (int(s.half), int(t["absolute_ms"]), str(t["label"]), str(t["player_id"]))
            covered.add(k)
            assign[k] = assign.get(k, 0) + 1
    elig = bas_df[~bas_df.label.isin(BAA_EXCLUDED_CLASSES)]
    uncovered = sum(1 for r in elig.itertuples()
                    if (int(r.half), int(r.position_ms), str(r.label), str(r.player_id)) not in covered)
    frames = (win_df.observation_end_frame - win_df.observation_start_frame)
    return {"windows_total": int(len(win_df)),
            "windows_h1": int((win_df.half == 1).sum()),
            "windows_h2": int((win_df.half == 2).sum()),
            "target_groups": {k: int(v) for k, v in grp.value_counts().items()},
            "baa_targets": int(win_df.baa_action_count.sum()),
            "uncovered_eligible": int(uncovered),
            "max_assignments_per_action": int(max(assign.values())) if assign else 0,
            "observation_frames": sorted(int(x) for x in pd.unique(frames))}


def pilot_regression(stats: dict, bas_meta: dict) -> list:
    """Compare window_stats() for 117093 (pilot rule, no video bound) with the pilot."""
    P = PILOT_117093
    problems = []
    for k in ("windows_total", "windows_h1", "windows_h2", "baa_targets", "uncovered_eligible"):
        if stats[k] != P[k]:
            problems.append(f"{k}: got {stats[k]}, pilot {P[k]}")
    if stats["target_groups"] != P["target_groups"]:
        problems.append(f"target_groups: got {stats['target_groups']}, pilot {P['target_groups']}")
    if bas_meta["n_actions"] != P["bas_events"]:
        problems.append(f"bas events: got {bas_meta['n_actions']}, pilot {P['bas_events']}")
    if stats["max_assignments_per_action"] > 1:
        problems.append("an action was assigned to more than one future window")
    if stats["observation_frames"] != [int(OBS_MS / FRAME_MS)]:
        problems.append(f"observation frame spans {stats['observation_frames']} != [750]")
    return problems


# ----------------------------------------------------------------------------
# 14. GSR half -> compact arrays (one streaming pass; windows are slices of these)
# ----------------------------------------------------------------------------
def gsr_half_to_arrays(gsr_path, n_frames: int, first_image_id: int) -> tuple:
    """Stream every annotation once and keep tactical entities (player/goalkeeper)
    with pitch coordinates (bbox_pitch x/y_bottom_middle, as in pilot Section 20).
    Returns (arrays dict, audit dict). Slots are sorted by (team, player_id) as the
    pilot did per window; a half can have more than 22 slots (substitutions).
    Implementation choice (not pilot-validated yet): one dense array per half at
    native 25 FPS instead of one file per window."""
    import array
    import ijson
    import numpy as np
    fr, pid_idx, xs, ys, roles = (array.array("i"), array.array("i"), array.array("f"),
                                  array.array("f"), array.array("b"))
    pids, team_of, team_conflicts = {}, {}, 0
    skipped = {"non_tactical": 0, "no_player_id": 0, "no_pitch_xy": 0, "out_of_range": 0}
    with Path(gsr_path).open("rb") as f:
        for ann in ijson.items(f, "annotations.item"):
            attrs = ann.get("attributes") or {}
            role = str(attrs.get("role", "")).strip().lower()
            if role not in TACTICAL_ROLES:
                skipped["non_tactical"] += 1
                continue
            pid = attrs.get("player_id")
            if pid is None:
                skipped["no_player_id"] += 1
                continue
            bp = ann.get("bbox_pitch") or {}
            x, y = bp.get("x_bottom_middle"), bp.get("y_bottom_middle")
            if x is None or y is None:
                skipped["no_pitch_xy"] += 1
                continue
            lf = int(ann["image_id"]) - first_image_id
            if not 0 <= lf < n_frames:
                skipped["out_of_range"] += 1
                continue
            pid = str(pid)
            if pid not in pids:
                pids[pid] = len(pids)
                team_of[pid] = attrs.get("team")
            elif attrs.get("team") != team_of[pid]:
                team_conflicts += 1
            fr.append(lf); pid_idx.append(pids[pid])
            xs.append(float(x)); ys.append(float(y)); roles.append(ROLE_CODE[role])
    order = sorted(pids, key=lambda p: (TEAM_CODE.get(team_of[p], 9), p))
    remap = np.empty(len(pids), dtype=np.int32)
    for slot, p in enumerate(order):
        remap[pids[p]] = slot
    F, S = n_frames, len(order)
    fr_np = np.frombuffer(fr, dtype=np.int32)
    slot_np = remap[np.frombuffer(pid_idx, dtype=np.int32)]
    pos = np.full((F, S, 2), np.nan, dtype=np.float32)
    mask = np.zeros((F, S), dtype=bool)
    role = np.full((F, S), -1, dtype=np.int8)
    flat = fr_np.astype(np.int64) * S + slot_np
    uniq, first_idx = np.unique(flat, return_index=True)
    dup_rows = int(len(flat) - len(uniq))
    f_i, s_i = fr_np[first_idx], slot_np[first_idx]
    pos[f_i, s_i, 0] = np.frombuffer(xs, dtype=np.float32)[first_idx]
    pos[f_i, s_i, 1] = np.frombuffer(ys, dtype=np.float32)[first_idx]
    mask[f_i, s_i] = True
    role[f_i, s_i] = np.frombuffer(roles, dtype=np.int8)[first_idx]
    per_frame = mask.sum(axis=1)
    arrays = {"positions_m": pos, "presence_mask": mask, "role_code": role,
              "team_code": np.array([TEAM_CODE.get(team_of[p], -1) for p in order], dtype=np.int8),
              "player_ids": np.array(order)}
    audit = {"frames": F, "slots": S, "rows_kept": int(len(uniq)),
             "duplicate_player_frame_rows": dup_rows, "team_conflicts": team_conflicts,
             "skipped": skipped, "frames_without_state": int((per_frame == 0).sum()),
             "entities_per_frame_min": int(per_frame.min()),
             "entities_per_frame_max": int(per_frame.max()),
             "entities_per_frame_mean": float(per_frame.mean()),
             "frames_with_22": int((per_frame == 22).sum())}
    return arrays, audit


# ----------------------------------------------------------------------------
# 15. Diagnostics for an excluded half (132877 H1). Human review decides.
# ----------------------------------------------------------------------------
def get_boxes_for_image_ids(gsr_path, image_ids) -> dict:
    """One streaming pass; image-space boxes of tactical entities for several frames."""
    import ijson
    want = {int(i) for i in image_ids}
    out = {i: [] for i in want}
    with Path(gsr_path).open("rb") as f:
        for ann in ijson.items(f, "annotations.item"):
            try:
                iid = int(ann["image_id"])
            except (KeyError, TypeError, ValueError):
                continue
            if iid not in want:
                continue
            attrs = ann.get("attributes") or {}
            if str(attrs.get("role", "")).strip().lower() not in TACTICAL_ROLES:
                continue
            bb = ann.get("bbox_image") or {}
            if all(k in bb for k in ("x", "y", "w", "h")):
                out[iid].append({"player_id": attrs.get("player_id"), "x": float(bb["x"]),
                                 "y": float(bb["y"]), "w": float(bb["w"]), "h": float(bb["h"])})
    return out


def extract_frame_at_pts(video_path, pts_arr, frame_index: int, out_jpg) -> float:
    """Grab decoded frame `frame_index` by fast accurate seek (-ss before -i is
    relative to the file start, so subtract PTS[0]). Returns the frame's PTS."""
    target = float(pts_arr[frame_index]) - float(pts_arr[0])
    cmd = ["ffmpeg", "-y", "-v", "error", "-ss", f"{max(0.0, target - 0.01):.3f}",
           "-i", str(video_path), "-frames:v", "1", "-q:v", "2", str(out_jpg)]
    subprocess.run(cmd, check=True)
    return float(pts_arr[frame_index])


def draw_boxes(jpg_in, boxes, jpg_out, title: str) -> None:
    from PIL import Image, ImageDraw
    im = Image.open(jpg_in).convert("RGB")
    d = ImageDraw.Draw(im)
    for b in boxes:
        d.rectangle([b["x"], b["y"], b["x"] + b["w"], b["y"] + b["h"]], width=4)
        d.text((b["x"], max(0, b["y"] - 15)), str(b["player_id"]))
    d.text((20, 20), title)
    im.save(jpg_out, quality=85)


def diagnose_half(manifest: list, match_id: str, half: int, checkpoint: Checkpoint | None = None) -> dict:
    """Checks to run BEFORE an excluded half may be used. Produces evidence only; it
    does not lift the exclusion. Writes to DIAG_DIR/<match>_H<half>/ on Drive:
      report.json  - GSR image-id continuity, XML vs GSR frame counts, full PTS audit
                     (gaps, duplicates, frames vs constant-rate expectation), recomputed
                     frame_count_diff / residual vs the Gate E record
      pts.npy      - full decoded PTS array (so it never has to be decoded again)
      overlay_*.jpg- naive vs timestamp-corrected overlays at 5 points across the half,
                     to see whether any misalignment is constant or grows over time."""
    import numpy as np
    m, h = str(match_id), int(half)
    out_dir = DIAG_DIR / f"{m}_H{h}"
    out_dir.mkdir(parents=True, exist_ok=True)
    rec = next(r for r in GATE_E_RECORDED if r[0] == m and r[1] == h)
    paths = []
    try:
        xml_paths = [fetch(it) for it in manifest_xml_items(manifest, m)]
        paths += xml_paths
        periods = parse_period_xml(xml_paths)
        gsr = fetch(manifest_item(manifest, m, "gsr", h)); paths.append(gsr)
        g = get_gsr_summary(gsr)
        video = fetch(manifest_item(manifest, m, "video", h)); paths.append(video)
        probe = ffprobe_video(video)
        pts = decoded_frame_pts(video)
        np.save(LOCAL_TMP / "pts.npy", pts)
        _atomic_write_bytes(out_dir / "pts.npy", lambda t: shutil.copyfile(LOCAL_TMP / "pts.npy", t))
        pr = pts_report(pts)
        fd_now = int(len(pts) - g["image_count"])
        cls_now = classify_alignment(fd_now, float(pts[0]))
        n_g = g["image_count"]
        n_common = min(n_g, len(pts))
        dur = (n_common - 1) / FPS
        t_points = sorted({t for t in (30.0, round(dur * 0.25, 2), round(dur * 0.5, 2),
                                       round(dur * 0.75, 2), round(dur - 30.0, 2))
                           if 0.0 <= t <= dur - 1.0 / FPS})
        img_ids = {t: g["first_image_id"] + int(round(t * FPS)) for t in t_points}
        boxes = get_boxes_for_image_ids(gsr, img_ids.values())
        overlays = []
        for t in t_points:
            k = int(round(t * FPS))
            naive_j = min(k, len(pts) - 1)
            corr_j = int(np.argmin(np.abs(pts - t)))
            for tag, j in (("naive", naive_j), ("corrected", corr_j)):
                raw_jpg = LOCAL_TMP / f"raw_{tag}_{t}.jpg"
                got_pts = extract_frame_at_pts(video, pts, j, raw_jpg)
                final = out_dir / f"overlay_t{t:08.2f}_{tag}.jpg"
                draw_boxes(raw_jpg, boxes[img_ids[t]], LOCAL_TMP / "o.jpg",
                           f"{m} H{h} GSR t={t:.2f}s | {tag} video frame {j} PTS {got_pts:.3f}s")
                _atomic_write_bytes(final, lambda tmp: shutil.copyfile(LOCAL_TMP / "o.jpg", tmp))
                raw_jpg.unlink(missing_ok=True)
                overlays.append({"gsr_time_s": t, "variant": tag, "video_frame": j,
                                 "video_pts": got_pts, "boxes": len(boxes[img_ids[t]]),
                                 "file": final.name})
        report = {
            "match_id": m, "half": h, "status": "OK", "created_at": now_utc(),
            "gate_e_record": {"frame_count_diff": rec[2], "first_pts": rec[3],
                              **classify_alignment(rec[2], rec[3])},
            "recomputed": {"frame_count_diff": fd_now, "first_pts": float(pts[0]), **cls_now},
            "matches_gate_e_record": fd_now == rec[2] and abs(float(pts[0]) - rec[3]) < 1e-3,
            "gsr": {k: v for k, v in g.items() if k not in ("first_image", "last_image")},
            "xml_period": periods[h], "xml_frames_equal_gsr": periods[h]["xml_frames"] == n_g,
            "video_probe": probe, "pts_audit": pr, "overlays": overlays,
            "note": "Evidence only. The exclusion stays until a person reviews this and "
                    "decides; update EXCLUDED_HALVES in common.py with the decision.",
        }
        save_json(report, out_dir / "report.json")
        if checkpoint:
            checkpoint.record({"match_id": m, "half": h, "status": "OK",
                               "report": str(out_dir / "report.json")})
        log_event("diagnostics", "diagnose_half_ok", match_id=m, half=h)
        return report
    except Exception as exc:
        if checkpoint:
            checkpoint.record({"match_id": m, "half": h, "status": "ERROR",
                               "error": f"{type(exc).__name__}: {exc}"})
        log_event("diagnostics", "diagnose_half_error", match_id=m, half=h,
                  error=f"{type(exc).__name__}: {exc}")
        raise
    finally:
        release(*paths)
        for p in LOCAL_TMP.glob("*"):
            _rm(p)


# ----------------------------------------------------------------------------
# 15. N2 visual features (GPU). Backbone/rate locked 2026-09-22 - see VISUAL_* above.
# ----------------------------------------------------------------------------
def visual_preprocess_frame(frame_bgr, out_height: int = VISUAL_INPUT_HEIGHT):
    """One decoded OpenCV (BGR, HxWx3, uint8) frame -> float32 CHW in [0, 1], RGB,
    resized so height == out_height with the panoramic aspect ratio preserved (no
    crop - the pilot's probe reduced spatially without cropping the wide frame).
    Framework-agnostic (plain numpy) so it can be unit-tested without torch/torchvision
    installed; normalization (mean/std) happens in the backbone's feature_fn instead."""
    import cv2
    import numpy as np
    h, w = frame_bgr.shape[:2]
    scale = out_height / h
    new_w = max(1, int(round(w * scale)))
    resized = cv2.resize(frame_bgr, (new_w, out_height), interpolation=cv2.INTER_AREA)
    rgb = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB).astype(np.float32) / 255.0
    return rgb.transpose(2, 0, 1)


def load_visual_backbone():
    """Loads the locked backbone (VISUAL_BACKBONE) on GPU if available, else CPU, and
    returns (feature_fn, device). feature_fn takes a batch of visual_preprocess_frame()
    outputs stacked into one array (N, 3, H, W) and returns (N, VISUAL_DIM) float32.
    All torch/torchvision use is confined to this function and feature_fn's closure,
    so extract_visual_features_half() below never imports torch directly and can be
    tested with a stub feature_fn on a machine without GPU or torch installed."""
    import numpy as np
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
                                 feature_fn, sample_every: int | None = None,
                                 batch_size: int = 32) -> tuple:
    """One continuous sequential decode of `video_path`, keeping every `sample_every`-th
    frame (default round(FPS / VISUAL_FPS) = 5, i.e. the pilot's own "advance by five
    decoded frames per step" rule) up to `n_native_frames`. Frames are never held in
    memory beyond one batch - matches the "process raw video once" principle used for
    N1's GSR arrays. Returns (features (K, VISUAL_DIM) VISUAL_DTYPE, timestamps (K,)
    half-local seconds computed from first_pts_sec assuming constant frame rate - cross
    check with pts_report(decoded_frame_pts(video_path)) before trusting this for a half
    that hasn't been audited, audit dict)."""
    import cv2
    import numpy as np
    sample_every = sample_every or int(round(FPS / VISUAL_FPS))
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
    timestamps = first_pts_sec + np.asarray(kept_idx, dtype=np.float64) / FPS
    audit = {"n_native_frames_requested": n_native_frames, "n_decoded": idx,
             "n_kept": len(kept_idx), "sample_every": sample_every,
             "feature_shape": list(arr.shape), "feature_dtype": str(arr.dtype)}
    if idx < n_native_frames:
        audit["short_decode"] = (f"decoded {idx} frames, expected at least "
                                 f"{n_native_frames} (video_frames_derived) - the video "
                                 "file has fewer frames than the alignment table predicts.")
    return arr, timestamps, audit


# ----------------------------------------------------------------------------
# Registry for assert_no_shadowing (must stay at the bottom of the file)
# ----------------------------------------------------------------------------
_PUBLIC_FUNCTIONS = sorted(
    n for n, o in list(globals().items())
    if callable(o) and not n.startswith("_") and getattr(o, "__module__", None) == __name__
)
