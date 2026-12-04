# Benchmark Results — ML Optimization Pipeline

## Per-Candidate Timing (105k rows, 30 features, undersampled ~60k)

### XGB (n_jobs=-1)
- Simple candidates (depth=4, n_est=300): ~3-5s each
- Complex candidates (depth=8, n_est=500): ~10-15s each
- 96 candidates full grid: **~12-22 minutes**

### RF (n_jobs=2, NOT -1)
- Simple candidates (depth=8, n_est=200): ~6s each
- Complex candidates (depth=None, n_est=400): ~18s each
- 54 candidates full grid: **~8-12 minutes**
- With `n_jobs=-1` (contention with XGB): ~18s/candidate → **~15-20 minutes**

## Walk-Forward Split Counts (n=105,054)

| win_frac | Splits | Notes |
|----------|--------|-------|
| 1.0      | 1      | Broken — only 1 window |
| 0.8      | 1      | Still broken |
| 0.6      | 3      | Recommended minimum |
| 0.5      | 4+     | Better statistical value |

## Model Performance Summary

### Backtest (in-sample)
| Model | PnL | Sharpe | MDD | Win% |
|-------|-----|--------|-----|------|
| XGB   | 74% | 5.72   | -0.8% | 92.2% |

### Walk-forward (3 folds, out-of-sample)
| Model | Score | Mean PnL | Mean MDD |
|-------|-------|----------|----------|
| RF    | 0.059 | ~0%      | -2.6%    |
| XGB   | 0.045 | ~0%      | -2.4%    |

Both models overfit severely. Walk-forward performance is the ground truth.
