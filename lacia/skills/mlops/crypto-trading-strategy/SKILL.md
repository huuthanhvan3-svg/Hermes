---
name: crypto-trading-strategy
description: "Develop, backtest, and optimize crypto trading strategies. Covers data fetching, feature engineering, SMC/technical analysis, walk-forward validation, risk management, and regime-aware strategy design."
version: 2.0.0
author: Lacia
platforms: [linux]
metadata:
  hermes:
    tags: [trading, crypto, backtest, smc, risk-management, strategy, mlops]
    related_skills: [ml-pipeline-backtest, ml-optimization-pipeline]

---

# Crypto Trading Strategy Development

## Purpose

### 1. Margin Type — ISOLATED (User Corrected 4x)

**Thứ tự bắt buộc (sai thứ tự = cháy account):**
```python
# Bước 1: Set ISOLATED margin TRƯỚC (mặc định là CROSS)
futures_request('POST', '/fapi/v1/marginType', 
    {'symbol':'SOLUSDT', 'marginType':'ISOLATED'}, signed=True)
# Bước 2: Set leverage sau
futures_request('POST', '/fapi/v1/leverage', 
    {'symbol':'SOLUSDT', 'leverage':3}, signed=True)
# Bước 3: Đọc balance thật (KHÔNG HARDCODE)
actual_bal = get_balance()
```

**Nếu đang có position cross:** close trước (MARKET opposite direction), wait 2s, retry.

### 2. Position Sizing — 10% Balance, 2% Risk

**User corrected this twice: 10% of $5K = $500, not $100.**
```python
# ĐÚNG:
actual_bal = get_balance()         # $5000
MARGIN_PCT = 0.10                   # 10% = $500
RISK_PCT = 0.02                     # 2% = $100

sl_dist = 1.5 * atr(14)
qty_by_risk = round(RISK_PCT * actual_bal / sl_dist * LEV, 1)
qty_by_margin = round(MARGIN_PCT * actual_bal * LEV / price, 1)
qty = min(qty_by_risk, qty_by_margin) if qty_by_risk > 0 else qty_by_margin
```

### 3. API Signature — URL Tự Xây (User Cost 30min Debug)

```python
# SAI: requests tự encode params
params['signature'] = sig
requests.get(url, params=params)  # != query đã ký → "Signature not valid"

# ĐÚNG: Build URL thủ công
server_time = requests.get(BASE + '/fapi/v1/time').json()['serverTime']
params['timestamp'] = server_time
params['recvWindow'] = 10000
query = '&'.join(f'{k}={v}' for k,v in sorted(params.items()))
sig = hmac.new(SECRET.encode(), query.encode(), hashlib.sha256).hexdigest()
url = BASE + path + '?' + query + '&signature=' + sig
requests.request(method, url, headers={'X-MBX-APIKEY': API_KEY})
```

### 4. PnL — Không Double-Count Leverage

```python
# SAI: pnl = pos_value * gross * LEVERAGE (LEVERAGE đã trong pos_value qua sizing)
# ĐÚNG:
gross_pnl = pos_value * gross_return
entry_fee = pos_value * FEE_TAKER
exit_fee = pos_value * (1 + gross_return) * FEE_TAKER
net_pnl = gross_pnl - entry_fee - exit_fee
```

## Binance Data Download (Full History)

```python
# Monthly ZIP từ: https://data.binance.vision/data/futures/um/monthly/klines/{symbol}/{interval}/
# Dùng ThreadPoolExecutor 10 workers
# Top 8 coins (futures pairs): BTCUSDT, ETHUSDT, BNBUSDT, SOLUSDT, XRPUSDT, ADAUSDT, DOGEUSDT, TRXUSDT
# 12 timeframes: 1m,3m,5m,15m,30m,1h,2h,4h,6h,8h,12h,1d
# Range: 2019-01 to current
# Total: ~8544 files, ~1.6GB compressed, ~6 min with threading
# Compression ratio ~2.6x → ~33GB uncompressed
```

## Core Principles
1. **Reproduce first, optimize second** — Always replicate the original strategy/results before modifying. No hybridization before baseline verification.
2. **Single timeframe first** — Get 15m working before adding MTF complexity. 15m > 5m for SMC (noise difference is enormous).
3. **Signal quality > quantity** — Filter signals by score/volume/trend alignment. Score >= 0.5 significantly improves Sharpe.
4. **Regime awareness** — Different strategies for trending vs ranging markets.
5. **Risk management is non-negotiable** — 1/10 capital per trade, SL=ATR-based, fee included, max 3 concurrent.
6. **Mỗi lệnh phải giải thích được** — timestamp, direction, entry, SL, TP, RR, lý do vào, lý do ra.
7. **User preference: reproduce exact before modify** — 'lam theo ban goc cho anh, xong tu do moi nghi them'. Không hybrid hóa trước khi verify baseline.

## Workflow

### 1. Data Fetching
```
# Fetch from Binance Futures API (fapi.binance.com)
# Timeframes: 15m for signals, 5m for entry timing
# Features: OHLCV + EMA55 + RSI14 + ATR + std55 + Keltner bands
# Save to data/<symbol>_15m_full.csv
# 1 fetch covers ~2.5 years at 15m = ~83k rows
```

### 2. Signal Generation (SMC)
- **Swing points**: Rolling window max/min (lookback=5), min swing size 0.2%
- **FVG**: Gap between candle i and i-2 where low[i] > high[i-2] (bullish) or high[i] < low[i-2] (bearish), min_gap=0.1%
- **Order Blocks**: Opposing candle before Break of Structure:
  - Bullish OB: bearish candle (close < open) followed by close > open (break up)
  - Bearish OB: bullish candle (close > open) followed by close < open (break down)
  - Search within 10 bars before BoS event
- **Quality scoring**: `min(1.0, bos_strength * 10 + volume_ratio * 0.3)`
  - bos_strength = % move of the breakout
  - volume_ratio = volume at OB / avg volume last 10 bars
  - Score >= 0.5 recommended for filtering

### 3. Risk Management (cố định cho backtest)
```
INITIAL_CAPITAL = 10000
POSITION_SIZE = 0.10  # 1/10 vốn mỗi lệnh
MAX_CONCURRENT = 3
LEVERAGE = 1  # no leverage until strategy proven
FEE = 0.0005  # 0.05% round-trip (Binance Futures avg)
SL = 2.0 × ATR(14)
TP = 3.0 × ATR(14)  # RR ratio ≈ 1:1.5
HORIZON = 8-12 bars max holding
```

### 4. Backtest Engine
```
Entry: Price retraces into OB zone (close < OB.high AND close > OB.low)
SL: entry ± SL_ATR × ATR (2x by default)
TP: entry ± TP_ATR × ATR (3x by default)
Trailing exit: 5% from peak (secondary exit)
Max holding: 8-12 bars (tertiary exit — last resort)
Position sizing: 10% of capital per trade, fixed (no compound)
Fee: 0.05% of trade value, each entry and exit
```

### 5. Walk-Forward Validation
- Train on 35% of data, val on 12.5%, test on 12.5%
- Window = 60% of data, step = 25% of window
- Minimum 3 folds for statistical significance
- frac sum must be ≤ 0.6 to get 2+ folds

### 6. Grid Search Optimization
Params to tune (in priority order):
| Parameter | Default | Grid |
|-----------|---------|------|
| min_score | 0.5 | [0.3, 0.5, 0.7] |
| SL_ATR | 2.0 | [1.5, 2.0, 3.0] |
| TP_ATR | 3.0 | [2.0, 3.0, 4.5] |
| horizon | 12 | [8, 12, 16] |

Composite score = WR×0.3 + min(ret/100,1)×0.3 + min(PF/3,1)×0.2 + min(RR/3,1)×0.2

### 7. Regime Analysis
```
ADX > 25 = trending  → prefer trend-following (SMC long bias)
ADX < 20 = ranging  → prefer mean-reversion or shorter horizon
BTC 2024-2025: 69.6% trending, avg ADX 33.3
Forward returns at 6 bars: mean 0.01%, std 0.64%
→ >5% move in 6 bars: 0% → trailing exit rarely works
```

## Key Pitfalls
- **Compounding bias**: High trade count × small pnl × compound = unrealistic returns. Always check avg PnL and exit reason distribution
- **Trailing exit never hitting**: If >90% exit due to max_holding, strategy = "buy and hold with stop loss" — not momentum trading
- **Overfitting to bull market**: Test on both trending and ranging periods. BTC buy-hold +87% but strategy only +43% → strategy underperforms in strong bull
- **ETH outperforms BTC**: ETH is sideways (-1.6%) and strategy generates +92%. Strategy adds value by trading range, not trend
- **Backtest log each trade**: timestamp, direction, entry, SL, TP, RR ratio, entry rationale, exit reason
- **Vectorize backtest**: Python loop on 83k rows × 162 combos = 13 min. Use numpy arrays, not pandas iloc series access
- **Fee matters**: 0.05% round-trip on 7000 trades = 700% total fee cost. Include it

## Quick Reference: Parameter Impact
```
min_score 0.3 → more trades (7000), lower WR (46-49%), higher total return
min_score 0.7 → fewer trades (500), higher WR (62%), lower total return (178%)
SL 1.5× → more SL hits, tighter risk
SL 2.0× → fewer SL hits, more max_holding
TP 2.0× → higher TP hit rate (30%), lower RR (1:1)
TP 4.5× → lower TP hit rate (9%), higher RR (1:3)
horizon 8 → more trades, less holding
horizon 16 → fewer trades, more momentum capture
```

## RL vs SMC: When to Use What

SMC-based strategy wins for this project. RL experiment (PPO+CNN-LSTM) failed because:
- 20 episodes × 5760 bars = 115k steps is NOT enough for RL convergence (need millions)
- Agent regressed to "buy and hold" — 100% Buy actions in backtest
- Needs GPU training (CPU too slow: 13 min for 81 SMC combos vs hours for 1000 RL episodes)
- Reward function needs engineering (punish losses, reward edge)
- RL adds complexity without proven edge over SMC for this data size

**Recommendation**: Stick with SMC + risk management for 15m data. Revisit RL only if:
- You have GPU (RTX 3050+)
- You can run 1000+ episodes
- You engineer a better reward function (Sharpe-based, not net worth)
- You have >5 years of data

## Best Parameters Found (grid search)
| Asset | min_score | SL | TP | Horizon | WR | Return | PF |
|-------|-----------|-----|-----|---------|-----|--------|-----|
| BTC | 0.3 | 1.5× | 4.5× | 8 | 46.2% | 43.8% | 1.31 |
| ETH | 0.3 | 1.5× | 4.5× | 8 | 49.5% | 92.1% | 1.45 |

### Signal Generation (Multi-Timeframe)

```
Scalping:  1m-5m ⇒ ATR=10, BaseMult=1.5, SL=1.0×, ER=14
Default:   5m-4h ⇒ ATR=14, BaseMult=2.0, SL=1.5×, ER=20  ← Best for 15m
Swing:    4h+   ⇒ ATR=21, BaseMult=2.5, SL=2.0×, ER=30
Crypto 24/7: ALL ⇒ ATR=14, BaseMult=2.8, SL=2.5×, ER=20
```

Rule: không bao giờ hybrid hóa trước khi verify baseline.

## Research Methodology: Multi-Repo Analysis (10 repos done)

### Process for cloning & researching a trading repo
1. **Clone shallow** (`git clone --depth 1`) — full history không cần thiết
2. **Đọc README trước** — hiểu mục đích, approach, result claims
3. **Đọc source code chính** — strategy logic, indicators, risk management
4. **Chạy backtest trên data của mình** — KHÔNG tin kết quả repo gốc
5. **So sánh với baseline (SMC 15m)** — nếu kém hơn, bỏ qua

### 10 repos studied & verdict

| # | Repo | Edge? | Best Return | PF |
|---|------|-------|-------------|----|
| 1 | ml-btc-gpt5 (XGBoost/RF) | ❌ Label sai | -0.1% | - |
| 2 | smc_quant (SMC rules) | ✅ SMC edge | +78.3% SOL | 1.67 |
| 3 | crypto-trading-drl (PPO+CNN) | ❌ Cần GPU | - | - |
| 4 | Crypto-Prophet-AI (RL) | ❌ Thiếu source | - | - |
| 5 | nautilus_trader (framework) | ⚙️ | - | - |
| 6 | Willy SATS (adaptive ST) | ❌ PF<1 mọi TF | -75% | 0.8 |
| 7 | LLM-TradeBot (multi-agent) | ❌ PF<1 mọi TF | -90% | 0.88 |
| 8 | OctoBot (framework) | ⚙️ 247MB | - | - |
| 9 | Superalgos (platform) | ⚙️ 1.5GB | - | - |
| 10 | claw-code (AI CLI) | N/A | - | - |

### Key lesson from 10 repos
- **Không có edge thuật toán nào vượt SMC 15m đơn giản** sau khi đã tính fee + risk management
- RL, multi-agent, adaptive bands, LLM — tất cả đều thua SMC rule-based
- Over-engineering là cái bẫy. SMC + risk management = đủ

## Live Testnet Monitoring

```bash
# Setup:
export BINANCE_TESTNET_API_KEY="..."
export BINANCE_TESTNET_SECRET="..."
python3 live_smc.py

# Script tự động:
# 1. Kết nối testnet Binance Futures
# 2. Set isolated margin + 3x leverage
# 3. Quét 15m bars mới mỗi 60s
# 4. Phát hiện SMC pattern (OB)
# 5. Nếu có OB + không position → MARKET entry
# 6. Monitor position → chờ TP/SL
# 7. Log ra terminal real-time
```

### Position Sizing (Live, User-Corrected)
```python
# ĐÚNG (User corrected this TWICE):
actual_bal = get_balance()         # $5000
margin_per = actual_bal * 0.10     # $500 (10% of real balance, NOT hardcoded $100)
risk_per = actual_bal * 0.02       # $100
qty_by_risk = round(risk_per / sl_dist * LEV, 1)
qty_by_margin = round(margin_per * LEV / price, 1)
qty = min(qty_by_risk, qty_by_margin)
```

## File Structure
```
data/
  <symbol>_15m_full.csv
  <symbol>_5m_with_indicators.csv
models_smc/
reports_smc/
reports_risk/
  btc_trades.json
  eth_trades.json
  btc_summary.json
  eth_summary.json
  btc_optimization.json
  eth_optimization.json
```

#### Reference files:
- `references/smc-strategy-lessons.md` — SMC implementation notes and code patterns
- `references/risk-mgmt-backtest-results.md` — Backtest results with risk management
- `references/grid-search-results.md` — Full grid search optimization results (81 combos)
#### Assets/Data:
- `/home/laciasupperai/ml-btc-gpt5/backtest_risk.py` — Full backtest with risk management
- `/home/laciasupperai/ml-btc-gpt5/optimize_params.py` — Grid search optimizer
- `/home/laciasupperai/ml-btc-gpt5/smc_btc_full.py` — SMC on BTC 15m full data
- `/home/laciasupperai/ml-btc-gpt5/smc_eth.py` — SMC on ETH 15m full data
- `/home/laciasupperai/ml-btc-gpt5/smc_enhanced.py` — SMC with signal quality scoring
- `/home/laciasupperai/ml-btc-gpt5/smc_mtf_fixed.py` — MTF SMC (15m+5m)
- `/home/laciasupperai/ml-btc-gpt5/smc_strategy.py` — Pure SMC single timeframe
- `/home/laciasupperai/ml-btc-gpt5/data/btcusdt_15m_full.csv` — BTC 15m 2024-01 to 2026-05
- `/home/laciasupperai/ml-btc-gpt5/data/ethusdt_15m_full.csv` — ETH 15m 2024-01 to 2026-05
