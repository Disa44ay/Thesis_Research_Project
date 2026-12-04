# Code map

[Roadmap](../README.md) | [Previous: Claims, limits and open work](08-claims-and-open-work.md)

Code segments tied to a decision or a bug. Each is copied from the file named above it.

## 1. A file is used only if it matches the lock

[common_v12.py](../code/pipeline/common_v12.py#L1068-L1074), lines 1068 to 1074:

```python
def fetch_verified(path_key: str, use_vault: bool = True, store_vault: bool = True,
                   allow_drive: bool = True, min_free_gb: float = MIN_FREE_GB) -> Path:
    """Return a local copy of a release file that is proven identical to the lock.

    Source order: existing scratch copy, Drive vault, Hugging Face at the pinned commit, Drive listing.
    Every candidate is downloaded to a .part file and verified before it is moved into place; a candidate
    that fails is deleted and the next source is tried. If none verifies, RuntimeError lists every failure."""
```

Led to: all reported results coming from one pinned release, on [a separate track](../archive/vault/14_decisions/2026-09-24%20-%20D1%20Separate%20v1.2%20Track.md).

## 2. Which player cells are masked

[preprocess_v12.py](../code/pipeline/preprocess_v12.py#L60-L65), lines 60 to 65:

```python
bx, by = np.abs(pos[..., 0]) - PITCH_HALF_X, np.abs(pos[..., 1]) - PITCH_HALF_Y
outside = mask & ((bx > GRID_X) | (by > GRID_Y))
far = mask & (np.maximum(bx, by) > FAR_M)
tp = team_present(mask, team_code)
per_slot_team = tp[:, np.asarray(team_code).astype(int)]
extra = outside & (per_slot_team > TEAM_MAX)
```

Led to: [the off-pitch rule](../archive/vault/14_decisions/2026-09-24%20-%20D5%20Off-Pitch%20Rule%20R4.md) and [cleaning before training](../archive/vault/14_decisions/2026-09-24%20-%20D9%20Clean%20Data%20Before%20N3.md).

## 3. Finding the time target

[N3_Train_B2B5_ColabPro_Retrain.ipynb](../notebooks/3_training/N3_Train_B2B5_ColabPro_Retrain.ipynb), cell 10, lines 12 to 24 (cells counted from 0):

```python
TIME_KEY_SPECS = [
    ('normalized_time', 'already_normalized'),
    ('time_to_action_ms', 'relative_ms'),
    ('event_ms', 'relative_ms'),
    ('time_ms', 'relative_ms'),
    ('timestamp_ms', 'relative_ms'),
    ('position_ms', 'absolute_ms_minus_reference'),
]
present = [(k, mode) for k, mode in TIME_KEY_SPECS if k in all_keys]
print('candidate time keys found:', present)

assert present, f'No known timestamp-field candidate found. Keys present: {sorted(all_keys)}.'
TARGET_TIME_KEY, TARGET_TIME_MODE = present[0]
```

`normalized_time` comes first in the list. Without it the key resolved to `position_ms`, an absolute match time, and most targets were clamped to 0 or 1. See [the failure note](../archive/vault/30_failures_and_fixes/BUG_TIME_TARGET_FIELD.md).

## 4. NaN cleanup and normalization

[N3_Train_B2B5_ColabPro_Retrain.ipynb](../notebooks/3_training/N3_Train_B2B5_ColabPro_Retrain.ipynb), cell 14, lines 55 to 65 (cells counted from 0):

```python
pos = np.nan_to_num(pos, nan=0.0, posinf=0.0, neginf=0.0)
vel = np.nan_to_num(vel, nan=0.0, posinf=0.0, neginf=0.0)
rel_vec = half_data['b4_relation_vector'][start_row:end_row].astype(np.float32)
pair_valid = half_data['b4_pair_valid'][start_row:end_row]
rel_vec = np.nan_to_num(rel_vec, nan=0.0, posinf=0.0, neginf=0.0)
if self.norm_stats is not None:
    ns = self.norm_stats
    pos = (pos - ns['pos_mean']) / ns['pos_std']
    vel = (vel - ns['vel_mean']) / ns['vel_std']
    rel_vec = (rel_vec - ns['rel_mean']) / ns['rel_std']
    pos[~presence] = 0.0; vel[~presence] = 0.0; rel_vec[~pair_valid] = 0.0
```

- Lines 55 to 59: absent players are stored as NaN, which [crashed B2 and B3](../archive/vault/30_failures_and_fixes/BUG_NAN_LEAK_STATE_INPUTS.md).
- Lines 60 to 65: the [z-score added after the first run](../archive/vault/14_decisions/2026-10-23%20-%20Apply%20Z-Score%20Normalization%20To%20State%20And%20Relation%20Inputs.md), with empty slots masked again.

## 5. A loss that cannot be used for stopping

[N3_Train_B2B5_ColabPro_Retrain.ipynb](../notebooks/3_training/N3_Train_B2B5_ColabPro_Retrain.ipynb), cell 18, lines 49 to 51 (cells counted from 0):

```python
raw_losses = torch.stack([actionness_loss, class_loss, time_loss])
precision = torch.exp(-log_vars)
total = (0.5 * precision * raw_losses + 0.5 * log_vars).sum()
```

The weighted total [has no lower bound](../archive/vault/30_failures_and_fixes/BUG_UNCERTAINTY_LOSS_UNBOUNDED.md), so [stopping uses the raw validation loss](../archive/vault/14_decisions/2026-10-01%20-%20Early%20Stopping%20On%20Raw%20Validation%20Loss.md).

## 6. The remove and replace probe

[01_checkpoint_load_check_and_modality_ablation.ipynb](../notebooks/4_analysis/01_checkpoint_load_check_and_modality_ablation.ipynb), cell 25, lines 20 to 36 (cells counted from 0):

```python
elif mode == 'zero_visual':
    out['visual'] = torch.zeros_like(batch['visual'])
elif mode == 'zero_state':
    out['pos'] = torch.zeros_like(batch['pos'])
    out['vel'] = torch.zeros_like(batch['vel'])
    out['rel_vec'] = torch.zeros_like(batch['rel_vec'])
    out['pair_valid'] = torch.zeros_like(batch['pair_valid'])
    out['presence'] = torch.zeros_like(batch['presence'])
elif mode in ('shuffle_visual', 'shuffle_state'):
    B = batch['visual'].shape[0]
    g = torch.Generator().manual_seed(seed)
    perm = torch.randperm(B, generator=g)
    if mode == 'shuffle_visual':
        out['visual'] = batch['visual'][perm]
    else:
        for k in ('pos', 'vel', 'presence', 'rel_vec', 'pair_valid'):
            out[k] = batch[k][perm]
```

Replace permutes within a batch of 16 consecutive windows, so the substitute comes from a nearby moment. This is why [the finding](07-what-the-models-use.md) says "nearby window".

## 7. Dropping the relation branch

[N3_B4_Diagnostics_T4_FIXED.ipynb](../notebooks/3_training/N3_B4_Diagnostics_T4_FIXED.ipynb), cell 16, lines 98 to 104 (cells counted from 0):

```python
def _maybe_drop(self, branch_name, x):
    p = self.branch_dropout.get(branch_name, 0.0)
    if p <= 0.0 or not self.training:
        return x
    B = x.shape[0]
    keep_mask = (torch.rand(B, 1, 1, device=x.device) > p).float()
    return x * keep_mask / max(1e-6, (1.0 - p))
```

The mask has one value per sample, so a dropped sample loses the whole branch. B4 with this at 0.4 is the "dropout" row in the nine-match table.

---

[Roadmap](../README.md) | [Previous: Claims, limits and open work](08-claims-and-open-work.md)
