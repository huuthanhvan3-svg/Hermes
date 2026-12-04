# Multi-Repo Research: 10 Repos Studied

## Methodology
1. Clone shallow (`--depth 1`)
2. Read README for approach + claims
3. Study source code (strategy logic, indicators, risk mgmt)
4. Run backtest on our data (Binance 15m, 24 months)
5. Compare against SMC 15m baseline

## Results Summary

| # | Repo | Approach | Our Verdict | Best Return |
|---|------|----------|-------------|-------------|
| 1 | ml-btc-gpt5 | XGBoost/RF with forward-return labels | ❌ Label generation sai. Model học noise | -0.1% |
| 2 | smc_quant | OB+FVG+BoS rule-based | ✅ SMC có edge thật. Fix trailing exit | +78.3% SOL |
| 3 | crypto-trading-drl | PPO + CNN-LSTM | ❌ Cần GPU. CPU 10h+ cho 1000 episodes | - |
| 4 | Crypto-Prophet-AI | Stable-Baselines3 + Gym | ❌ Thiếu source code chính | - |
| 5 | nautilus_trader | Rust+Python trading framework | ⚙️ Professional. Dùng cho production | - |
| 6 | Willy SATS (v1.9.0) | Adaptive SuperTrend + TQI | ❌ PF < 1 mọi timeframe. Quá nhiều flips | -75% |
| 7 | LLM-TradeBot | Multi-agent + ADF | ❌ PF < 1. 4000+ trades, -90% | -90% |
| 8 | OctoBot | Full trading bot platform | ⚙️ 247MB. Quá nặng cho research | - |
| 9 | Superalgos | Visual node-based platform | ⚙️ 1.5GB. Port conflict | - |
| 10 | claw-code | Rust AI CLI agent harness | N/A Không phải trading tool | - |

## Key Takeaways

### SMC edge is real — and beats every ML/RL/adaptive approach tested
- SMC 15m + 3x + risk mgmt = +78.3% SOL, PF 1.67
- Every other approach (ML, RL, multi-agent, adaptive indicators) PF < 1 or requires GPU that we don't have

### What to NOT waste time on
- **SuperTrend-based strategies** on 15m: too many flips, PF < 1
- **Multi-signal fusion** without strict filtering: 4000+ trades, fee carnage
- **LLM agents** for trading: expensive, slow, no proven edge
- **Frameworks** (nautilus, OctoBot, Superalgos): great for production, overkill for research

### What to reuse from others
- **nautilus_trader**: BarDataWrangler for loading bar data, backtest engine with fee calculation
- **LLM-TradeBot**: exit conditions (RSI regime, MACD momentum, BB position) — apply as secondary exits
- **Willy SATS**: TQI concept is interesting but doesn't beat simple SMC
