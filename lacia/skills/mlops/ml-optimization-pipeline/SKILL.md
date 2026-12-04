---
name: ml-optimization-pipeline
description: "Run full ML hyperparameter optimization and backtest pipeline for trading models. Covers grid search, threshold tuning, walk-forward evaluation, and report generation. Key principle: never truncate grid search or reduce candidates without explicit user approval."
triggers:
  - optimize trading model
  - hyperparameter tuning
  - grid search
  - backtest pipeline
  - threshold optimization
  - walk-forward evaluation
  - trading model optimization
  - full optimization pipeline
---

# ML Optimization Pipeline

## Core Principle: Full Grid Search Only

**NEVER truncate grid search or reduce candidates without explicit user approval.**

The user wants full grid search (no `max_try` limits, no random subsampling of candidates). If the grid is large, report the estimated time and let the user decide — do not silently cut it.

## Pipeline Stages

### 1. Fetch Data
```bash
python3 fetch_btcusdt_futures_5m.py --months 12 --symbol BTCUSDT --interval 5m --log INFO
```
Output: `data/btcusdt_perp_5m_raw.csv`, `data/btcusdt_perp_5m_with_indicators.csv`

### 2. Train Baseline
```bash
python3 train_btcusdt_signals.py --csv data/btcusdt_perp_5m_with_indicators.csv \
  --horizon 12 --threshold 0.0075 --models lr rf xgb --log INFO
```
Output: `models/best_model_*.joblib`, `reports/`

### 3. Optimize (Full Grid)
```bash
python3 -u optimize_trading_model.py \
  --csv data/btcusdt_perp_5m_with_indicators.csv \
  --horizon 12 --threshold 0.0075 \
  --models xgb rf --imbalance undersample \
  --cost 0.0012 --log INFO > /tmp/optimize.log 2>&1
```

**CRITICAL:** Run with `python3 -u` (unbuffered) and redirect directly to file (`>`), NOT pipe through `tee`. Piping through `tee` causes output buffering — logs won't appear in real-time, making it impossible to track progress.

Output: `models_opt/best_trading_model_*.joblib`, `reports_opt/opt_summary.json`

### 4. Generate Report
```bash
python3 generate_trading_report.py \
  --csv data/btcusdt_perp_5m_with_indicators.csv \
  --model models_opt/best_trading_model_xgb.joblib \
  --summary reports_opt/opt_summary.json --log INFO
```
Output: `reports_opt/trading_report.txt`, `reports_opt/trade_examples.csv`

## Environment Compatibility

### pandas 3.x
- `.floor("T")` → `.floor("min")` (deprecated alias removed)
- `Timestamp.utcnow()` → `Timestamp.now('UTC')`

### scikit-learn 1.8+
- `LogisticRegression(multi_class='multinomial')` → remove `multi_class` param (now default)

### xgboost
- Install: `pip install xgboost --break-system-packages` (on Debian/Ubuntu with externally-managed env)

## Performance Notes

### Backtest Vectorization
The original `backtest()` function uses a Python loop over each row — extremely slow for 105k+ rows. Vectorize with numpy:
- Find entry/exit indices with a single loop
- Compute trade returns with `np.where` vectorized operations
- This gives ~50x speedup

### evaluate_window Optimization
- Fit model ONCE per candidate, then optimize thresholds on the already-computed proba
- Do NOT refit the model for each threshold/persistence combo

### n_jobs Contention
XGB uses `n_jobs=-1` (8 threads). If RF also uses `n_jobs=-1`, thread contention slows both down. **Set RF to `n_jobs=2`** in the grid params. Empirically: RF `n_jobs=2` takes ~8s/candidate vs `n_jobs=-1` which can take 18s+ when XGB is also running.

### walk_forward_splits Math (n=105k rows)
- `win_frac = 1.0` (0.6+0.2+0.2): win=105k → **1 split only** (broken)
- `win_frac = 0.8` (0.5+0.15+0.15): win=84k → **1 split only** (still broken)
- `win_frac = 0.6` (0.35+0.125+0.125): win=63k, step=25k → **3 splits**: [0,63k], [15k,78k], [31k,94k]
- `win_frac = 0.5` (0.3+0.1+0.1): win=52k → **4+ splits**

**Always verify `len(splits)` before running.** The repo default (0.6+0.2+0.2=1.0) is broken — only produces 1 window.

### Model Save Bug
`optimize_trading_model.py` saves only `best_trading_model_{best_name}.joblib` for the overall winner. If RF wins but the file is named `best_trading_model_xgb.joblib`, the old XGB model persists. Always verify which model won from `opt_summary.json` and check the corresponding `.joblib` file exists.
- XGB candidate: ~3-6s each (depends on n_estimators, max_depth) with vectorized backtest
- RF candidate: ~5-8s each with `n_jobs=2` (use `n_jobs=2` NOT `-1` to avoid contention with XGB's 8 threads)
- XGB 96 candidates full grid: **~12-15 minutes** with vectorized backtest
- RF 12 candidates (reduced grid): **~2.5 minutes** with `n_jobs=2`
- Full walk-forward (5 folds x 2 models): **~5 minutes**
- **Total pipeline: ~20-25 minutes** (with vectorized backtest and reasonable RF grid)

### Progress Tracking
Add log statements every N candidates to track progress:
```python
if (gi+1) % 10 == 0 or gi == 0:
    logging.info('[%s] candidate %d/%d done, best_score=%.4f, elapsed=%.1fs',
                 model_name, gi+1, len(grid), best_local[0], time.time()-t0)
```

## SMC Integration (Smart Money Concept)

When the user wants to integrate SMC (Order Blocks, Fair Value Gaps, Break of Structure) into the ML pipeline:

### Approach 1: SMC-Based Labels
Replace the forward-return-threshold labels with SMC-derived labels:
```python
from smc_labels import SMCLabelGenerator, generate_smc_features

# Generate SMC labels
label_gen = SMCLabelGenerator(horizon=12, min_strength=0.2, ob_proximity_pct=0.005)
labels = label_gen.generate_labels(df)

# Generate SMC features (12 new features)
smc_features = generate_smc_features(df)
```

Typically produces ~2-3% non-zero labels (mostly NEUTRAL). This is normal.

### Approach 2: Hybrid (SMC Signals + ML Filter)
Use SMC to generate raw signals, then use ML to filter:
1. Detect SMC setups (OB + FVG + BoS)
2. For each setup, extract features at detection time
3. Label: 1 if setup was profitable within horizon, 0 otherwise
4. Train ML to predict setup success probability

### Approach 3: SMC Features Only
Keep original labels but add SMC features to the feature set:
```python
smc_features = generate_smc_features(df)
feature_cols = original_features + list(smc_features.columns)
```

### Performance Note
SMC detection involves row-by-row loops and is slow on 105k+ rows. For the `find_swing_points` method, the lookback parameter controls speed vs accuracy (default=5 is reasonable). The full detection pipeline takes ~30-60s for 105k rows. Run once and cache the results. Do NOT run inside cross-validation loops — compute once on the full dataset, then split.

### Column Name Convention
The repo uses lowercase column names (`open`, `high`, `low`, `close`, `volume`). SMC code must use lowercase — the original `smc_labels.py` used uppercase and needs `sed -i` fix before use.

1. **Don't pipe through `tee`** — use `python3 -u` with direct `>` redirect
2. **Don't truncate grid** — user explicitly wants full search
3. **Check process is actually running** — use `ps aux | grep optimize` to verify CPU%, don't rely on log output alone
4. **Kill stale processes** — before starting new run, kill any leftover optimize processes: `kill -9 <PID>`
5. **Background process timeout** — long-running processes may get killed by session timeout. Use `nohup` or `screen` for safety
6. **EncodedModel pickle issue** — classes defined in `__main__` scope can't be unpickled in a different session. When saving model artifacts with custom wrapper classes, include the class definition in any script that loads the artifact before calling `joblib.load()`
7. **walk_forward_splits with frac=1.0** — if `train_frac + val_frac + test_frac = 1.0`, only 1 split is generated. Even `frac=0.8` with n=105k only gives 1 split (win=84k, step=33k, second window exceeds n). Need `frac ≤ 0.6` for 2+ folds. Use `train_frac=0.35, val_frac=0.125, test_frac=0.125` (sum=0.6) for meaningful multi-fold walk-forward
8. **n_jobs contention** — XGB (`n_jobs=-1`, 8 threads) + RF (`n_jobs=-1`) = thread contention and slowdown. Set RF to `n_jobs=2` when running in same pipeline as XGB
9. **Relative paths** — cronjobs and background processes may have a different CWD. Always use absolute paths
10. **Model save bug** — `optimize_trading_model.py` only saves `best_trading_model_{best_name}.joblib` for the overall winner. If RF wins, the old XGB `.joblib` file persists on disk. Always verify from `opt_summary.json` which model actually won and check the corresponding `.joblib` file exists. If the winning model's `.joblib` is missing, retrain and save it manually.
11. **Process stuck detection** — A process showing 600%+ CPU but no log output for 10+ minutes is likely stuck in a long computation (not buffered output). Check with `strace -p <PID>` or just kill and restart. If CPU is 0% for >5 minutes, the process is truly dead.

12. **generate_trading_report.py model mismatch** — `generate_trading_report.py` reads `summary['model']` from `opt_summary.json` to determine `best_model_name`. If `optimize_trading_model.py` saved the summary, `summary['model']` may be a serialized object string like `"<__main__.EncodedModel object at 0x...>"` instead of `"xgb"` or `"rf"`. This causes the report to fallback to `'xgb'` as default. **Fix:** Before running `generate_trading_report.py`, manually create a clean summary JSON with `"model": "rf"` (or `"xgb"`) and `"best_model": "rf"`, and pass it via `--summary`. Also pass `--model` explicitly to point to the correct `.joblib` file.

## Reference Files

- `references/backtest-vectorization.md` — numpy vectorization pattern for backtest loops (~75x speedup)
- `references/process-management.md` — output buffering, process health checks, nohup usage
- `references/pandas3-sklearn18-compat.md` — pandas 3.x and sklearn 1.8+ breaking changes

## Report Interpretation

Key metrics in `trading_report.txt`:
- `cum_return`: Total PnL over test period
- `sharpe`: Annualized Sharpe ratio
- `max_drawdown`: Worst peak-to-trough decline
- `win_rate`: Percentage of winning trades
- `precision_long`/`precision_short`: Precision for each signal type
- `threshold_long`/`threshold_short`: Recommended probability thresholds
- `persistence`: Required consecutive bars for signal confirmation
