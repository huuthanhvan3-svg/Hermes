# PG Slot API — Live Session Findings (2026-05-17)

## Working API: `apislotget.replit.app/api/games`
- 259 games, 13 providers
- No auth required
- Returns: `plus_count`, `minus_count`, `details` (rtp, volatility, maxWin, features, paylines, reels), `view_count`, `demo_link`, `image_url`

## Computed Win Rate
```python
wr = plus_count / (plus_count + minus_count) * 100   # min 10 votes required
```
Only 190/259 games meet threshold (>10 total votes).

## Live Vote Totals (2026-05-17)
- `plus_count`: 24,686
- `minus_count`: 4,409  
- **Total:** 29,095

## Top WR Games (min 10 votes)
| WR | Game | plus | minus |
|----|------|------|-------|
| 94.5% | Spellmaster | 120 | 7 |
| 93.8% | Emotiwins | 15 | 1 |
| 93.1% | Mahjong Wins 3 Black Scatter | 27 | 2 |
| 92.9% | Mahjong Wins 3 Black Scatter | 679 | 52 |
| 92.6% | Olympus Wins Super Scatter | 112 | 9 |
| 92.5% | Golden Pinata Hold & Win | 37 | 3 |
| 91.8% | Mahjong Wins 2 | 423 | 38 |
| 90.6% | Chocolate Deluxe Demo (PG Soft) | 29 | 3 |
| 90.3% | Sweet Bonanza Super Scatter | 149 | 16 |

## Critical Missing Data (ALWAYS EMPTY)
| Field | Reason |
|-------|--------|
| `details.minBet` | Not in this API — empty for ALL 259 games |
| `details.maxBet` | Not in this API — empty for ALL 259 games |

**DO NOT substitute. Omit the feature entirely.**

## Data Coverage
| Metric | Value |
|--------|-------|
| Games with >10 votes | 190/259 (73%) |
| Games with features list | 180/259 (69%) |
| Games with 0 votes | 69/259 (27%) |

## API Status
- `?provider=PG%20Soft` → works (filter doesn't reduce count)
- `?sort=wr` → does NOT actually sort by WR
- `/api/providers` → error
- `/api/stats` → error
- `/api/pg/games` → error

## Other Probed Endpoints (DEAD)
- `https://api-config.prodevreal.com/api/pg/slot-games` → 403 (token expired)
- `https://manage.prodevreal.com/api/banner-list` → 403 (token expired)
- `https://slot-pg-by-ai.prodevreal.com/` → returns HTML (React SPA shell)
- `https://slot-pragmatic-play-plus.real-develop.com/` → returns HTML (SPA shell)
- `https://slot-pg-evo-plus.real-develop.com/` → active site, same ecosystem

## Key Implications for Dashboard
1. **Rankings must use WR × Bayesian shrinkage** (prior = 50%, prior_weight = 50)
2. **Bet level % display is NOT available** from any accessible API
3. **Trending = vote velocity** (delta per interval), which works in client-side only
4. **Always verify against the deployed `pg-slot-pro`** at `huuthanhvan3-svg.github.io/pg-slot-pro` before claiming data is new
