# Benchmark Results — ML Pipeline Backtest

## Environment
- 105k rows, 30 features, BTCUSDT 5m, 12-month data
- Undersampled to ~60k rows (balanced LONG/SHORT vs NEUTRAL)
- Machine: 8-core CPU

## Per-Candidate Timing

### XGB (n_jobs=-1, 8 threads)
| n_estimators | max_depth | Time/candidate |
|--------------|-----------|----------------|
| 300          | 4         | ~3-5s          |
| 300          | 6         | ~5-8s          |
| 300          | 8         | ~8-12s         |
| 500          | 4         | ~5-8s          |
| 500          | 6-8       | ~10-15s        |

96 candidates full grid: **~12-22 minutes** (depends on grid composition)

### RF (n_jobs=2)
| n_estimators | max_depth | Time/candidate |
|--------------|-----------|----------------|
| 200          | 8         | ~6s            |
| 200          | 15        | ~8s            |
| 200          | None      | ~10s           |
| 400          | 8         | ~10s           |
| 400          | 15        | ~14s           |
| 400          | None      | ~18s           |

54 candidates full grid: **~8-12 minutes** with `n_jobs=2`
54 candidates with `n_jobs=-1`: **~15-20 minutes** (thread contention with XGB)

### RF n_jobs Comparison (standalone, no XGB running)
| n_jobs | n_est=100 | n_est=300 |
|--------|-----------|-----------|
| 1      | 11.3s     | 34.2s     |
| -1     | 3.2s      | 8.8s      |

When XGB is also running (n_jobs=-1), RF with `n_jobs=-1` slows to ~18s/candidate due to contention. Use `n_jobs=2` for RF.

## Walk-Forward Split Counts (n=105,054)

| win_frac | step | Splits | Window sizes (train/val/test) |
|----------|------|--------|-------------------------------|
| 1.0      | 42k  | 1      | 63k/21k/21k                   |
| 0.8      | 33k  | 1      | 50k/17k/17k                   |
| 0.6      | 25k  | 3      | 36k/13k/13k                   |
| 0.5      | 21k  | 4      | 31k/10k/10k                   |

## Empirical Model Performance

### Original Labels (forward-return threshold)
#### Backtest (in-sample, full data)
| Model | PnL   | Sharpe | MDD   | Trades | Win%  |
|-------|-------|--------|-------|--------|-------|
| XGB   | 74%   | 5.72   | -0.8% | 64     | 92.2% |
| RF    | ~0%   | ~0     | ~0%   | ~55    | ~40%  |

#### Walk-forward (3 folds, out-of-sample)
| Model | Score | Mean PnL | Mean Sharpe | Mean MDD |
|-------|-------|----------|-------------|----------|
| RF    | 0.059 | ~0%      | negative    | -2.6%    |
| XGB   | 0.045 | ~0%      | negative    | -2.4%    |

### SMC Labels (OB+FVG+BoS, vectorized)
#### Walk-forward (3 folds, out-of-sample)
| Model | Mean PnL | Mean Sharpe | Mean MDD | Win%  | P_long | P_short |
|-------|----------|-------------|----------|-------|--------|---------|
| XGB   | +0.2%    | -24.4       | -4.8%    | 39.7% | 0.259  | 0.114   |
| RF    | -0.0%    | +10.3       | -2.3%    | 34.7% | 0.062  | 0.184   |

**Key findings**:
- SMC labels improve Precision LONG from 0.167 → 0.259 (+55%) vs original labels
- Both label approaches fail on walk-forward (negative Sharpe)
- Overfitting remains severe — backtest metrics are misleading
- RF more conservative (fewer trades, lower MDD) but also lower PnL
- XGB more aggressive (more trades, higher MDD) with slightly better PnL

### Pure SMC Strategy (no ML, from starckyang/smc_quant)
| Metric | BTC 5m (our data) | ETH 15m (repo gsmc_quant) |
|--------|-------------------|---------------------------|
| PnL    | -16.5%            | +91% train, +53% test     |
| Win%   | 49.5%             | 23% train, 50% test       |
| MDD    | -34.7%            | -28.2% train, -16.6% test |
| Trades | 3320              | -                         |

**Root cause of underperformance**: Different timeframe (5m vs 15m), different asset (BTC vs ETH), different market regime. The SMC strategy gốc was designed for 15m trending markets. 5m has more noise and false signals.

## Backtest Vectorization Impact
- Original loop-based backtest: ~0.5-1.0s per call × 8 threshold combos = ~4-8s per candidate just for backtest
- Vectorized backtest: ~0.01s per call × 8 combos = ~0.08s per candidate
- **Speedup: ~50-100x** for the backtest portion

## SMC Label Generation Performance
| Dataset size | Time  | LONG% | SHORT% | NEUTRAL% |
|--------------|-------|-------|--------|----------|
| 105k rows    | 0.8s  | 5.1%  | 5.2%   | 89.7%    |
| 5k rows      | 0.05s | 5.0%  | 5.3%   | 89.7%    |

## SMC Feature Generation Performance
| Dataset size | Time  | Features |
|--------------|-------|----------|
| 105k rows    | 8.5s  | 8        |
| 5k rows      | 0.3s  | 8        |
