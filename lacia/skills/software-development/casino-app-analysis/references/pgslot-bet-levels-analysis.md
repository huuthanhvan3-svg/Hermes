# PG Slot Dashboard -- Bet Level & Data Pipeline Analysis

## The Fabricated-Data Problem

The PG Slot Pro dashboard (deployed on GitHub Pages) used `dailySeed()`, `calcBetChance()`, and `dailyRange()` to generate fake winrate bars, bet percentages, play scores, and hot times. This violated Rule #1 (never fabricate data).

**Symptoms:**
- Rankings never changed -- Mahjong, Aztec always at top
- Bet levels showed fake `%` values (e.g., 88%, 56%, 26%, 79%)
- Winrate bar was based on composite fake score, not real WR
- The user's reference tool had dynamic rankings that changed; ours was static

**Root cause:** The `dailySeed()` function uses date + game index to produce deterministic "random" values that look real but are actually fabricated per-day hashes. Every value computed from it (playScore, betFollow%, timeH, jackpotFreq, etc.) is fake.

**Fix:** Remove all `dailySeed()`, `calcBetChance()`, `dailyRange()` functions. Rankings must come from real `plus_count / (plus_count + minus_count)` ratios only.

## Bet Level System

PG Soft games use a fixed 26-level bet system in VND:

```
L1=0.4k  L2=0.8k  L3=1.2k  L4=1.6k  L5=2.0k
L6=2.4k  L7=2.8k  L8=3.2k  L9=3.6k  L10=4.0k
L11=4k   L12=8k   L13=12k  L14=16k  L15=20k
L16=24k  L17=28k  L18=32k  L19=36k  L20=40k
L21=60k  L22=100k L23=160k L24=200k L25=500k L26=1000k
```

Mapping: Default=L1(0.4k), Min=L10(4k), Medium=L20(40k), Max=L26(1000k)

These are game constants (catalogued, not from API). Hardcoded as `BET_LEVELS` array in JS.

## Data Pipeline

### Architecture

**Pattern A: Server-backed (slot_dashboard/)**
- Path: `/home/laciasupperai/slot_dashboard/`
- `fetch_engine.py` fetches `apislotget.replit.app/api/games` every 60s
- Computes WR from plus/minus votes
- Tracks vote history in `history.json` for trend analysis (up/down/stable)
- Saves to `dashboard_data.json` + `data.js` (embedded JS)
- Data includes: title, provider, win_rate, plus, minus, total_votes, rtp, volatility, max_win, demo, image, trend, source

**Pattern B: Client-only (GitHub Pages)**
- Repo: `github.com/<REDACTED>/pg-slot-pro`
- Live: `https://<REDACTED>.github.io/pg-slot-pro/`
- Fetches `apislotget.replit.app/api/games` directly from browser
- No backend = no history tracking, no trend computation
- Previously had fake dailySeed() calculations -- now removed

### Real Data Sources

| Source | URL | Data | Status |
|--------|-----|------|--------|
| apislotget | `https://apislotget.replit.app/api/games` | plus_count, minus_count, view_count, details.rtp, details.volatility, details.maxWin | ✅ Working |
| api-config | `https://api-config.prodevreal.com/api/pg/slot-games` | Vote data (token: <REDACTED>) | ❌ 403 expired |
| manage | `https://manage.prodevreal.com/api/banner-list` | Banners (token: <REDACTED>) | Mixed |

### The Only Real Dynamic Data

The `plus_count` and `minus_count` fields change as users vote on games. Vote velocity (delta per interval) is the basis for real-time ranking changes. Games with recent plus votes rise, games without fall.

**WR trend algorithm (from fetch_engine.py):**
- Track last 5 WR snapshots per game
- diff = latest_wr - first_wr (in those 5)
- diff > 3 = "up", diff < -3 = "down", else "stable"

## API Structure

```json
{
  "games": [{
    "id": 568,
    "title": "Game Name Demo Play Free Demo Slot",
    "provider": "PG Soft",
    "plus_count": 63,
    "minus_count": 10,
    "view_count": 6,
    "image_url": "https://...",
    "demo_link": "https://public.eajzzxhro.com/demo/?gi=2058347&lang=en",
    "details": {
      "rtp": "96.75%",
      "volatility": "High",
      "maxWin": "5,000x",
      "paylines": "10,000",
      "reels": "6",
      "maxBet": "",
      "minBet": ""
    },
    "last_reset_date": "2026-05-08",
    "created_at": "2026-05-10T05:46:21.817218"
  }]
}
```

**Note:** minBet and maxBet are EMPTY for all 259 games -- DO NOT substitute.

## Script Locations

- Server dashboard: `/home/laciasupperai/slot_dashboard/`
  - `fetch_engine.py` -- data fetch + history + trend
  - `start_server.py` -- HTTP server on port 8889
  - `dashboard_data.json` -- cached data
  - `history.json` -- WR history per game
  - `data.js` -- embedded JS object for frontend
- GitHub Pages: `/home/laciasupperai/pg_dashboard/`
  - `index.html` -- deployed site
  - `pg-slot-pro.apk` -- APK download (3.2MB debug build)
- Old analysis: `/home/laciasupperai/Downloads/<REDACTED>/`
