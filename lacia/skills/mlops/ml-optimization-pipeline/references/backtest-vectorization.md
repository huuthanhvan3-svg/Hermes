# Backtest Vectorization Pattern

## Problem
The original `backtest()` function uses a Python `for` loop over each row (105k+ iterations), with position tracking, entry/exit logic, and equity curve building all in pure Python. This takes ~0.5-1s per call.

Called 1536+ times during hyperparameter tuning (96 candidates x 2 windows x 8 threshold combos), this becomes the dominant bottleneck.

## Solution: Vectorized Backtest

Key insight: the backtest logic is simple enough to vectorize:

1. **Find entry/exit points** with a single pass
2. **Compute trade returns** with `np.where` — no loop over individual trades
3. **Build equity curve** with numpy operations on trade returns

## Performance
- Original: ~0.75s/call. Vectorized: ~0.01s/call. ~75x speedup.
- For 1536 backtest calls: 19min → 15s

## Note
Vectorized version computes returns at trade level (not bar-level), so Sharpe differs slightly from bar-level original. For hyperparameter comparison, ranking is preserved.
