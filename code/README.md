# Code

The shared Python modules. The notebooks that import them are in [notebooks/](../notebooks/README.md).

## Dataset release v1.2, the track behind the reported results

| Module | What it does |
|---|---|
| [common_v12.py](pipeline/common_v12.py) | Pins the dataset to one commit, checks every file by size and hash, holds the shared helpers |
| [preprocess_v12.py](pipeline/preprocess_v12.py) | Flags and masks unusual player cells and frames. Original arrays are never changed |
| [n2_v12.py](pipeline/n2_v12.py) | Video features for match 132877 |
| [followup_b_v12.py](pipeline/followup_b_v12.py) | Check: player-to-ball distance against frame lag |
| [followup_c_v12.py](pipeline/followup_c_v12.py) | Check: video motion against game-state motion, per lag |
| [followup_d_v12.py](pipeline/followup_d_v12.py) | Check: class tables, event times and a null scan before training |

## Dataset release v1.0, the first track

| Module | What it does |
|---|---|
| [common.py](pipeline_v1_0/common.py) | Shared module for the first acquisition and feature notebooks |

The dataset changed from v1.0 to v1.2, so a separate v1.2 track was started and the v1.0 track was left as it was. See
[D1 Separate v1.2 Track](../archive/vault/14_decisions/2026-09-24%20-%20D1%20Separate%20v1.2%20Track.md).

## Are these the files that ran

| Module | Evidence |
|---|---|
| `preprocess_v12.py` | Same content as the copy that `V12_N1c_v2_decision_preprocess_and_visualize` writes. SHA-256 starts `b26c274ca6a0` |
| `n2_v12.py` | Same content as the copy that `N2_v12_132877_extract` writes. SHA-256 starts `a37babd1cddd` |
| `common_v12.py` | Version 0.5.1. Its hash, `e4f00edc3091`, appears in saved run records. The acquisition notebooks write the earlier 0.5.0, `6434525c3877` |
| `followup_b_v12.py`, `followup_c_v12.py`, `followup_d_v12.py`, `common.py` | Not verified by hash |

Hashes are of the files with LF line endings.

## Running it

The code expects Google Colab, a mounted Drive and, for downloads, a Hugging Face token stored as the Colab secret
`HF_TOKEN`. The dataset is not in this repository.
