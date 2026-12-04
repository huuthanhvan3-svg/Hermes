# Grid Search Results — 81 combinations × BTC + ETH
# Run: 2026-05-14, 13 phút, CPU-only

## Best Overall (by composite score)
min_score=0.3, SL=1.5×ATR, TP=4.5×ATR, horizon=8

| Asset | WR | Return | PF | Trades | RR | TP hit | SL hit | MaxHold |
|-------|-----|--------|-----|--------|-----|--------|--------|---------|
| BTC | 46.2% | 43.8% | 1.31 | 6,688 | 3.00 | 9% | 27% | 64% |
| ETH | 49.5% | 92.1% | 1.45 | 7,084 | 3.00 | 9% | 26% | 65% |

## Best Per-Asset (by score)

### BTC Top 5
1. ms=0.3 sl=1.5 tp=4.5 h=8 → WR 46.2% ret 43.8% PF 1.31
2. ms=0.3 sl=1.5 tp=4.5 h=16 → WR 43.5% ret 41.9% PF 1.30
3. ms=0.3 sl=1.5 tp=4.5 h=12 → WR 44.3% ret 36.6% PF 1.24
4. ms=0.3 sl=2.0 tp=4.5 h=8 → WR 48.0% ret 42.9% PF 1.26
5. ms=0.5 sl=1.5 tp=4.5 h=16 → WR 44.5% ret 24.7% PF 1.37

### ETH Top 5
1. ms=0.3 sl=1.5 tp=4.5 h=8 → WR 49.5% ret 92.1% PF 1.45
2. ms=0.3 sl=1.5 tp=4.5 h=16 → WR 45.8% ret 91.6% PF 1.42
3. ms=0.3 sl=2.0 tp=4.5 h=8 → WR 51.5% ret 95.9% PF 1.45
4. ms=0.3 sl=1.5 tp=4.5 h=12 → WR 47.1% ret 85.4% PF 1.42
5. ms=0.3 sl=2.0 tp=4.5 h=16 → WR 49.8% ret 95.0% PF 1.46

## Key Insights
- **min_score=0.3 dominates** (more trades, higher total return despite lower WR)
- **TP=4.5× generates RR 3:1** but hit rate only 9% — TP quá xa, 91% trades exit via SL/max_hold
- **SL=1.5× ties with SL=2.0×** — no clear winner, SL 2.0× gives higher WR but lower total return
- **Horizon=8 wins** — shorter holding reduces exposure time
- **BTC underperforms buy-hold** (+87.3%) → needs trend bias filter
- **ETH outperforms buy-hold** (-1.6% → +92.1%) → strategy works best in sideways markets
