# pandas 3.x / sklearn 1.8+ Compatibility Fixes

## Problem
Older code using `pd.Timestamp.floor("T")` and `LogisticRegression(multi_class=...)` breaks on modern environments.

## Fix 1: pandas `floor("T")` → `floor("min")`

**Affected file:** `fetch_btcusdt_futures_5m.py` line ~124

```python
# OLD (broken in pandas 3.x):
start_ts = (now - pd.DateOffset(months=months)).floor("T")

# NEW:
start_ts = (now - pd.DateOffset(months=months)).floor("min")
```

Also fix `Timestamp.utcnow()` deprecation:
```python
# OLD:
now = pd.Timestamp.utcnow().tz_localize("UTC") if pd.Timestamp.utcnow().tzinfo is None else pd.Timestamp.utcnow()
# NEW:
now = pd.Timestamp.now("UTC")
```

## Fix 2: sklearn `multi_class` param removed

**Affected file:** `train_btcusdt_signals.py` (3 occurrences: lines ~248, ~367, ~462)

```python
# OLD (broken in sklearn 1.8+):
LogisticRegression(max_iter=1000, multi_class='multinomial', class_weight=class_weight)

# NEW:
LogisticRegression(max_iter=1000, class_weight=class_weight)
```

The `multi_class='multinomial'` is now the default behavior in sklearn 1.8+ and the parameter was removed.

## Fix 3: Grid Search Truncation (optimize_trading_model.py)

**The code randomly subsamples the hyperparameter grid to 24 candidates.** This silently throws away 75% of the search space.

```python
# OLD (in optimize_trading_model.py ~line 457):
# Evaluate a subset if grid is large
max_try = 24
if len(grid) > max_try:
    np.random.seed(42)
    grid = list(np.random.choice(grid, size=max_try, replace=False))

# NEW (run full grid):
# Evaluate full grid (no truncation)
max_try = len(grid)
```

**Always run full grid unless the user explicitly asks to speed things up.**

**Reality check on timing:** Full XGB grid (96 candidates) on 105K rows with this repo's `evaluate_window` (which itself sweeps a 4×4×3 threshold/persistence grid with full backtesting per candidate) takes **30+ minutes**. With only 1 walk-forward split (see bug below), the tuning has low statistical value for the time cost. Set expectations with the user.

## Fix 4: Walk-Forward Split Bug (optimize_trading_model.py)

**Problem:** Default `train_frac=0.6, val_frac=0.2, test_frac=0.2` sums to 1.0, making `window = n * 1.0 = entire dataset`. The `while end > n` check exits immediately → only 1 split.

**Impact:** Hyperparameter tuning evaluates all candidates on the same single window — very low statistical robustness.

**Fix:** Either accept single-window tuning (faster, less robust) or patch fractions to sum ≤ 0.8:
```python
# In walk_forward_splits() call, use:
train_frac=0.5, val_frac=0.15, test_frac=0.15  # sums to 0.8
```

Also note: even with 5 folds configured, the tuning loop only uses `splits[:2]` (line 466), so at most 2 windows are used for tuning.

## Fix 5: Output Buffering in Piped Commands
```bash
sed -i 's/\.floor("T")/.floor("min")/g' fetch_btcusdt_futures_5m.py
sed -i "s/multi_class='multinomial', //g" train_btcusdt_signals.py
sed -i 's/pd.Timestamp.utcnow()/pd.Timestamp.now("UTC")/g' fetch_btcusdt_futures_5m.py
**Always run full grid unless the user explicitly asks to speed things up.**

**Reality check on timing:** Full XGB grid (96 candidates) on 105K rows with this repo's `evaluate_window` (which itself sweeps a 4×4×3 threshold/persistence grid with full backtesting per candidate) takes **30+ minutes**. With only 1 walk-forward split (see bug below), the tuning has low statistical value for the time cost. Set expectations with the user.

## Fix 4: Walk-Forward Split Bug (optimize_trading_model.py)

**Problem:** Default `train_frac=0.6, val_frac=0.2, test_frac=0.2` sums to 1.0, making `window = n * 1.0 = entire dataset`. The `while end > n` check exits immediately → only 1 split.

**Impact:** Hyperparameter tuning evaluates all candidates on the same single window — very low statistical robustness.

**Fix:** Either accept single-window tuning (faster, less robust) or patch fractions to sum ≤ 0.8:
```python
# In walk_forward_splits() call, use:
train_frac=0.5, val_frac=0.15, test_frac=0.15  # sums to 0.8
```

Also note: even with 5 folds configured, the tuning loop only uses `splits[:2]` (line 466), so at most 2 windows are used for tuning.

## Fix 5: Output Buffering in Piped Commands

**Problem:** `python3 script.py 2>&1 | tee log.txt` buffers output — nothing appears for minutes.

**Fix:** Use `python3 -u` with direct redirect, no pipe:
```bash
python3 -u script.py > log.txt 2>&1 &
tail -f log.txt  # monitor in another terminal
```

## Verification
```bash
python3 -c "import pandas as pd; print(pd.Timestamp.now('UTC').floor('min'))"
python3 -c "from sklearn.linear_model import LogisticRegression; print(LogisticRegression().get_params())"
```
