# SMC Strategy — Session Learnings

## What Works
- **SMC 15m single timeframe** on BTC: Sharpe 72.7, Return 178%, MDD -2.6% (score >= 0.7)
- **SMC 15m on ETH**: Sharpe 83.4, Return 616%, MDD -4.0% (score >= 0.7)
- **Signal quality filter** (score >= 0.5-0.7) significantly improves Sharpe
- **50% position sizing** with compounding works well
- **2% SL + 5% trailing + 6 bars horizon** is the best parameter set found

## What Doesn't Work
- **Trailing exit barely triggers** — 99.5% of trades exit due to max_holding
- **5m timeframe too noisy** for standalone SMC — use only for entry timing
- **ML + SMC hybrid** underperforms pure SMC (Sharpe -24 vs 72)
- **Forward-return labels** worse than SMC-based labels

## Key Insight
The strategy is effectively "buy and hold with stop loss" — not true momentum trading. The trailing exit (5-20%) rarely triggers because BTC/ETH 15m doesn't move enough in 6-12 bars. This is a **regime issue**, not a strategy issue.

## Market Regime Analysis (BTC 15m, 2024-2025)
- Trending: 69.6% (ADX avg 33.3)
- Ranging: 13.9%
- Forward return 6 bars: mean 0.01%, std 0.64%
- Forward return 12 bars: mean 0.03%, std 0.90%
- **>5% move in 6 bars: 0%** — trailing exit will never trigger

## Next Steps
1. Increase horizon to 12-24 bars for more momentum capture
2. Or reduce trailing threshold to 2-3%
3. Or add regime detection — only trade when volatility expands
4. Consider mean-reversion for low-vol regimes

## Repos Researched
- **smc_quant** (starckyang): Pure SMC on ETH 15m, +91% train, +53% test
- **Crypto-Prophet-AI** (dylanatl15): RL-based (Stable-Baselines3), +31.9% BTC
- **ml-btc-gpt5** (domingochavezspecops): ML classification baseline
