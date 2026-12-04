# SMC + Risk Management Backtest Results (2026-05-14)

## BTC 15m (2024-01 to 2026-05)
- Best: min_score=0.3, SL=1.5xATR, TP=4.5xATR, horizon=8
- Trades: 6,688 | WR: 46.2% | Return: 43.8% | PF: 1.31
- Exit max_hold 64%, SL 27%, TP 9%
- vs Buy-Hold +87.3%: underperforms -43.5%

## ETH 15m (2024-01 to 2026-05)
- Best: min_score=0.3, SL=1.5xATR, TP=4.5xATR, horizon=8
- Trades: 7,084 | WR: 49.5% | Return: 92.1% | PF: 1.45  
- Exit SL 26%, max_hold 65%, TP 9%
- vs Buy-Hold -1.6%: outperforms +93.7%

## RL Test Failure
20 episodes PPO+CNN-LSTM: 100% Buy actions. Need GPU+1000 episodes minimum.
