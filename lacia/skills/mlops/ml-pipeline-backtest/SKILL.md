---
name: ml-pipeline-backtest
description: Run ML training + backtest pipelines for crypto futures (Binance). Handles data fetching, feature engineering, model training, hyperparameter tuning, walk-forward backtest, and report generation. Covers common pandas/sklearn version compatibility issues and background process patterns in Hermes.
---

# ML Pipeline Backtest - Crypto Futures

## When to use
- User wants to backtest a trading strategy on Binance futures data
- User wants to train ML models for LONG/SHORT/NEUTRAL signals
- User wants to optimize hyperparameters with walk-forward validation
- User shares a GitHub repo for ML trading and wants to run it

## Workflow

### 1. Clone & Inspect
```bash
git clone <repo_url>
find . -type f -name "*.py" | head -30
```
Read README, all Python files, existing reports. Understand the full pipeline before touching anything.

### 2. Install Dependencies
```bash
pip install requests pandas numpy scikit-learn joblib xgboost
```

### 3. Fix Version Compatibility (common issues)

See `references/pandas3-sklearn18-compat.md` for exact sed commands and verification.

**pandas `Timestamp.floor("T")` deprecation:**
```python
# OLD (broken in pandas 3.x):
start_ts = (now - pd.DateOffset(months=months)).floor("T")
# NEW:
start_ts = (now - pd.DateOffset(months=months)).floor("min")
```

**scikit-learn `multi_class` param removed from LogisticRegression:**
```python
# OLD (broken in sklearn 1.8+):
LogisticRegression(multi_class='multinomial', class_weight=class_weight)
# NEW:
LogisticRegression(class_weight=class_weight)
```
Use `sed -i "s/multi_class='multinomial', //g"` to fix all occurrences.

### 4. Run Pipeline Steps

**Fetch data:**
```bash
python3 fetch_btcusdt_futures_5m.py --months 12 --symbol BTCUSDT --interval 5m --log INFO
```

**Baseline training:**
```bash
python3 train_btcusdt_signals.py --csv data/btcusdt_perp_5m_with_indicators.csv \
  --horizon 12 --threshold 0.0075 --models lr rf xgb --log INFO
```

**Optimized pipeline (full grid):**
```bash
python3 optimize_trading_model.py --csv data/btcusdt_perp_5m_with_indicators.csv \
  --horizon 12 --threshold 0.0075 --models xgb rf --imbalance undersample --cost 0.0012 --log INFO
```

**Generate report:**
```bash
python3 generate_trading_report.py --csv data/btcusdt_perp_5m_with_indicators.csv \
  --model models_opt/best_trading_model_xgb.joblib --summary reports_opt/opt_summary.json --log INFO
```

### 5. Background Process Pattern

**CRITICAL: Python output buffering kills real-time log visibility.**

When you pipe Python through `tee` (e.g., `python3 script.py 2>&1 | tee log.txt`), Python buffers stdout and **nothing appears in the log until the process exits or the buffer fills** (can be 10+ minutes for long jobs). This makes it impossible to monitor progress.

**Solutions (pick one):**

Option A — `python3 -u` (unbuffered) with direct redirect (no pipe):
```bash
python3 -u optimize_trading_model.py ... > /tmp/run.log 2>&1 &
# Then monitor with:
tail -f /tmp/run.log
```

Option B — `PYTHONUNBUFFERED` env var:
```bash
PYTHONUNBUFFERED=1 python3 optimize_trading_model.py ... > /tmp/run.log 2>&1 &
```

Option C — `script` for TTY-required output:
```bash
script -q -c "python3 -u optimize_trading_model.py ..." /tmp/run.log
```

**DO NOT use** `python3 ... | tee log.txt` for long-running processes — you will not see output in real-time and will appear stuck.

**For Hermes background processes**, use `background: true` with `notify_on_complete: true` and direct redirect (no pipe to tee). Poll with `tail -f` on the log file.

### 6. Walk-Forward Split Bug

If `train_frac + val_frac + test_frac = 1.0`, the window = entire dataset → only 1 split (the code's `while end > n` check exits immediately). This means hyperparameter tuning only evaluates on a single window, defeating the purpose.

**Verify before running:** Check `n_folds` from `walk_forward_splits()` — if it returns 1 or 0, the grid fractions need fixing. In `optimize_trading_model.py`, the default is `train_frac=0.6, val_frac=0.2, test_frac=0.2` which sums to 1.0 → broken. Either patch the fractions to sum to ≤ 0.8, or accept single-window tuning (less robust but faster).

**Also**: Even with 5 folds configured, the code only uses `splits[:2]` for hyperparameter tuning (line 466), which is fine for speed but worth knowing.

### 6b. Walk-Forward Split Math

With n=105k rows, the number of splits depends on `win_frac = train_frac + val_frac + test_frac`:
- `win_frac = 1.0` (0.6+0.2+0.2): win=105k → **1 split only** (broken)
- `win_frac = 0.8` (0.5+0.15+0.15): win=84k → **1 split only** (still broken — step=33k, second window starts at 33k, ends at 117k > 105k)
- `win_frac = 0.6` (0.35+0.125+0.125): win=63k → **2 splits** (step=25k: [0,63k], [25k,88k])
- `win_frac = 0.5` (0.3+0.1+0.1): win=52k → **3 splits**

For meaningful walk-forward with 105k rows, use `win_frac ≤ 0.6`. The default in the repo (0.6+0.2+0.2=1.0) is broken — always verify `len(splits)` before running.

### 7. Grid Search Reality Check

Full grid search on this repo is **extremely slow** in practice:

- XGB 96 candidates × evaluate_window (which sweeps a 2×2×2 threshold/persistence grid) = **~12-15 minutes** with vectorized backtest
- RF 12 candidates (reduced grid) × evaluate_window = **~2.5 minutes** with `n_jobs=2`
- With only 1 walk-forward split (see bug above), all candidates evaluate on the same single window — the tuning has very low statistical value for the time cost
- **Recommendation**: Unless user explicitly demands full grid, cap at 24 candidates and inform the user. If user says "full", set expectations: "This will take ~15 minutes for XGB alone, running in background."

**n_jobs Contention**: When XGB uses `n_jobs=-1` (all 8 cores), RF should use `n_jobs=2` to avoid thread contention. Running both at `n_jobs=-1` causes each to spawn 8 threads that compete, actually slowing both down. Set RF to `n_jobs=2` in the grid params.

**Practical RF Grid** (12 candidates, ~2.5 min total):
```python
rf_grid = []
for n in [200, 400]:
    for md in [8, 15, None]:
        for mss in [2, 5]:
            rf_grid.append({'n_estimators': n, 'max_depth': md, 'min_samples_split': mss, 'n_jobs': 2})
```

**Always run grid search in background** with `python3 -u` and direct redirect:
```bash
python3 -u optimize_trading_model.py ... > /tmp/optimize.log 2>&1 &
```
Then monitor with `tail -f /tmp/optimize.log`. Never use `| tee` — output buffering will hide progress for 10+ minutes.

## Pitfalls

- **NEVER reduce grid size or skip tuning steps without asking the user first.** If the user says "full data" or "full grid", run the complete original grid. In `optimize_trading_model.py`, look for `max_try = 24` or similar truncation — change to `max_try = len(grid)` for full search. Ask before optimizing for speed. **User explicitly stated: always ask before cutting candidates.**

- **REPRODUCE FIRST, OPTIMIZE LATER.** When user shares a reference repo (e.g., starckyang/smc_quant), the FIRST step is to reproduce the original repo's results exactly — same timeframe, same asset, same logic. Do NOT hybridize with ML or add modifications before verifying the baseline works. User explicitly stated: "em làm theo bản gốc cho anh. xong từ đó mới nghĩ thêm chiến lược tối ưu hóa thử. em chạy tầm bậy tầm bạ tốn time." Only after reproducing the baseline should you propose optimizations.

- **Timeframe matters enormously.** A strategy that works on 15m (starckyang's SMC: +91% train, +53% test) can fail completely on 5m (our reproduction: -16.5% PnL, -34.7% MDD). 5m has significantly more noise. When reproducing a repo, use the SAME timeframe if possible, or explicitly note the difference and set expectations that results may vary.

- **Don't hybridize before verifying the baseline.** Adding ML filters to SMC signals, or SMC labels to ML models, before verifying each component works independently, creates compounding confusion. Test each layer in isolation first.
- **Grid search is slow**: 96 XGB candidates × walk-forward × threshold grid can take 30+ minutes. Set expectations. Run in background with `python3 -u` and monitor via `tail -f`. See section 7 for details.
- **Always verify walk-forward split count** before running optimization. Print `len(splits)` and window sizes. If only 1 split, the fractions sum to 1.0 and need fixing.
- **Check data range** after fetching — ensure it covers the expected period.
- **Read all existing reports** before running new experiments to understand baseline performance.
- **Label imbalance** is typical in crypto signals (90%+ NEUTRAL). Use undersample or class_weight.
- **Overfitting red flags**: Sharpe > 5, MDD < 2%, win rate > 85% on backtest almost certainly means overfitting or look-ahead bias. Always compare backtest vs walk-forward metrics — if walk-forward is dramatically worse (e.g., Sharpe 5.7 → -118), the model is not generalizing.
- **XGB vs RF empirical result** (105k rows, 30 features, BTCUSDT 5m, 12-month): XGB significantly outperformed RF on backtest (Sharpe 5.72 vs RF's negative). On walk-forward with 3 folds, RF actually beat XGB (RF score 0.0588 vs XGB score 0.0445), but both had negative mean PnL on walk-forward test sets. This suggests the features/approach needs fundamental improvement, not just model selection.
- **Model save bug**: `optimize_trading_model.py` only saves `best_trading_model_{best_name}.joblib` for the overall winner. If RF wins, the XGB model file is NOT overwritten with RF — the old XGB file persists. Always check `opt_summary.json` to see which model actually won, and verify the corresponding `.joblib` file exists. If not, the winning model needs to be retrained and saved manually.
- **`opt_summary.json` overwrite bug**: When `optimize_trading_model.py` runs, it overwrites `opt_summary.json` with `best_artifacts` which contains the serialized model object (e.g., `<__main__.EncodedModel object at 0x...>`). This corrupts the JSON for later use by `generate_trading_report.py`. **Workaround**: Before running `generate_trading_report.py`, create a clean summary JSON manually with just the metadata fields needed (`model`, `best_model`, `prob_thresholds`, `persistence`, `best_params`, `features`, `agg`). Do NOT use the `opt_summary.json` directly from `optimize_trading_model.py`.
- **`generate_trading_report.py` CWD issue**: The script uses relative paths for `args.outdir` (default `'reports_opt'`). If CWD is not the repo root, output goes to a different `reports_opt/` directory. **Always use absolute paths** for `--csv`, `--model`, `--summary`, and set `--outdir` explicitly.
- **SMC label generation**: When integrating Smart Money Concept (SMC) labels into the pipeline, the label distribution is typically very imbalanced (~97% NEUTRAL). This is normal — SMC setups are rare by design. Use `min_strength=0.1` (not 0.2) for more signals — with 0.2 you get very few labels. The vectorized implementation in `smc_labels_fast.py` runs in 0.8s for 105k rows. Key SMC features: `fvg_bullish_20`, `fvg_bearish_20`, `fvg_total_20`, `dist_swing_high`, `dist_swing_low`, `bos_signal`, `trend`, `vol_regime`. Always verify label distribution after generation — expect ~5% LONG, ~5% SHORT, ~90% NEUTRAL.
- **XGBoost label encoding**: XGBoost requires classes [0, 1, 2], NOT [-1, 0, 1]. Always encode labels before fitting: `label_to_idx = {c: i for i, c in enumerate(sorted(unique(y)))}` then `y_enc = [label_to_idx[v] for v in y]`. Apply same encoding to validation/test. When predicting, map back via `idx_to_label`. This applies to ALL XGBoost usage in the pipeline, including final model fitting.
- **walk_forward_splits fix**: The repo default `train_frac=0.6, val_frac=0.2, test_frac=0.2` sums to 1.0, producing only 1 split. Fix by changing to `train_frac=0.35, val_frac=0.125, test_frac=0.125` (sum=0.6) which gives 3 splits with step=0.25. Always verify `len(splits)` before running optimization.
- **Relative path trap**: When running Python scripts from cron/background, CWD may differ from repo root. ALWAYS use absolute paths for `--csv`, `--model`, `--summary`, `--outdir`, `--modeldir`. Relative paths silently write to wrong directories.
- **Process stuck detection**: Long-running optimize processes can appear stuck (no log output for 10+ minutes) even when CPU is high (600%+). This is usually output buffering. Kill and restart with `python3 -u` and direct `>` redirect. If CPU is actually 0% for >5 minutes, the process is truly dead.
- **Label `build_labels` bug in quick scripts**: When computing `lower_wick`, the pattern `d['lower_wick'] = d[['open','close']].min(axis=1) - d['low']` followed by `d['lower_wick'] = d['lower_wick'] / d['close']` is correct. But if you accidentally overwrite the column before dividing (e.g., assigning a different computation to `lower_wick` in between), the wick values become wrong. Always verify feature distributions after engineering.

## SMC Strategy (Pure — No ML)

When reproducing SMC-based strategies (e.g., starckyang/smc_quant), use the **pure SMC approach first** — no ML hybridization.

### Key Differences from ML Approach
- **Entry**: Price retraces into Order Block zone (not model.predict)
- **Stop loss**: At OB boundary (e.g., entry × 0.95 for long, × 1.05 for short)
- **Exit**: Trailing stop (e.g., 20% reversal from top) or max holding period
- **Position sizing**: Fixed % of capital per trade (e.g., 50%)
- **Equity curve**: `equity[-1] * (1 + pnl * INVESTMENT_PCT)` — NOT `equity[-1] * (1 + pnl)` (that's 100% allocation, causes exponential blowup)

### Critical: Position Sizing in Equity Curve
```python
# WRONG — 100% allocation per trade, compounds exponentially:
equity.append(equity[-1] * (1 + pnl))

# CORRECT — 50% allocation per trade:
equity.append(equity[-1] * (1 + pnl * INVESTMENT_PCT))
```
Using 100% allocation with 2000+ trades produces absurd returns (e.g., +10,000%) that are NOT realistic. Always use `INVESTMENT_PCT` multiplier.

### Multi-Timeframe (MTF) Enhancement
Once pure SMC baseline is verified on 15m, can add 5m for entry timing:
1. **15m**: Generate SMC signals (OB + FVG + BoS) — trend confirmation
2. **5m**: Enter when price retraces to 15m OB zone — precise timing

**MTF Implementation Pattern:**
- Pre-compute which 5m bars are "near" 15m signals (within 75 min = 15 bars)
- Only loop over those 5m bars (not all 105k) — massive speedup
- For each qualifying 5m bar, find active 15m signal and check entry conditions

### SMC Detection Components
1. **Swing Points**: Rolling max/min over lookback window (default 5)
2. **FVG**: `low[i] > high[i-2]` (bullish) or `high[i] < low[i-2]` (bearish), with min gap threshold
3. **Order Block**: Last opposing candle before BoS (bearish candle before bullish move = bullish OB)
4. **BoS**: Price breaks previous swing high (uptrend) or swing low (downtrend)

### Timeframe Matters
- 15m: Less noise, clearer trends, fewer but higher-quality signals
- 5m: More noise, more false signals, but better entry timing
- **Always test on the same timeframe as the reference repo first** before changing

### Reproduction Checklist
1. Same asset (or note difference)
2. Same timeframe (or note difference)
3. Same indicator parameters
4. Same risk management (SL %, trailing %, max holding)
5. Same position sizing
6. Compare results — if significantly different, debug before optimizing

## Key Metrics to Report
- Cumulative return, Sharpe ratio, Max Drawdown
- Number of trades, Win rate, Avg duration
- Precision/Recall for LONG and SHORT separately
- Walk-forward fold consistency (if folds vary wildly, model is unstable)
- Feature importance ranking

## Reference Files

- `references/pandas3-sklearn18-compat.md` — pandas 3.x and sklearn 1.8+ breaking changes
- `references/benchmark-results.md` — empirical timing and performance data for XGB/RF on this pipeline
- `references/smc-integration.md` — Smart Money Concept (OB/FVG/BoS) integration for label generation and feature engineering
