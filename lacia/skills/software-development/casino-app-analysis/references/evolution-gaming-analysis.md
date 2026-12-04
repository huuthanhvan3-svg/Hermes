# Evolution Gaming (EVO) Frontend Analysis

**Date**: 2026-05-16
**Context**: Attempt to access Evolution Gaming Ice Fishing (Câu Cá Sông Băng) for game history analysis and prediction tool

## Access Status

| Domain | Protected By | Access |
|---|---|---|
| `tmrw4awcas.evo-games.com` | Akamai CDN | ❌ Blocked (even with bm_s cookies) |
| `static.egcdn.com` | None (CDN) | ✅ Public |
| `bv88visa.com` | Cloudflare | ✅ With session cookies |

## Manifest Structure

Evolution frontend at `static.egcdn.com/frontend/evo/r2/manifest.json`:

- **env**: production
- **version**: 6.20260515.233613.61997-4415d7eadb-r2
- **apiVersion**: 2.2.1
- **publicPath**: /frontend/evo/r2/
- **192 game apps** listed (as of 2026-05-16)
- Common assets: runtime, vendor, commons, pixi8, spine, ne, rng bundles
- Each app entry has: assets array, adaptive field (mobile/desktop loader)

## Games Found in Manifest

Notable game shows:
- crazytime, funkytime, monopoly (multiple versions), megaball
- lightning dice/ball/lotto/bacbo, sicbo
- roulette (30+ variants), baccarat (8+ variants)
- blackjack (multiple), craps, sicbo
- ne-* (NetEnt slots): 70+ slot games
- slots.ne, slots.btg, slots.nlc, slots.rt - slot lobby apps

**Ice Fishing NOT found** as a dedicated app. It's likely launched through the generic game wrapper.

## CDN Manifest Deep Scan (2026-05-16)

```json
{
  "env": "production",
  "publicPath": "/frontend/evo/r2/",
  "version": "6.20260515.233613.61997-4415d7eadb",
  "apiVersion": "2.2.1",
  "apps": {
    "lobby": 6 assets,
    "crazytime": 6 assets,
    "monopoly": ~5 assets,
    "lightningdice": ~4 assets,
    "ne-*": 70+ slot games,
    ...
  }
}
```

**192+ game apps total** — confirmed by enumerating `Object.keys(manifest.apps).length`.
- Not just Evolution games: includes NetEnt slots (ne-*), BTG, NLC, RT game lobbies
- Common shared bundles: runtime, vendor, commons, pixi8, spine, ne, rng
- Each app entry has `assets` array (JS/CSS chunks) and optional `adaptive` field (mobile vs desktop)
- `apiVersion: 2.2.1` is the frontend API version, not the data API

**Ice Fishing status**: NOT found as a standalone app entry. Ice Fishing likely runs through the generic game launcher/wrapper app, making its data part of the main lobby API, not a separate chunk.

## Bundle Analysis Attempts

Cached/saved frontend bundles analyzed:
- `/tmp/evo_history.js` — `crazytime.history.*.js` downloaded successfully (public CDN)
- It's a React component file — SVG sector rendering, state management. No API URLs, no data access patterns. Pure UI.
- **Ice Fishing history JS does NOT exist** as a separate file — either the game is new enough to not have a dedicated history component, or uses the generic one shared across all games.

## Data Access Conclusion

**There is NO public REST API for Evolution Gaming game data.** The frontend components are public (CDN), but the data APIs require:
- Authenticated session (EVOSESSIONID)
- Browser TLS fingerprint matching (Akamai)
- The correct casino backend URL (varies per casino partner)

Trying to find a "public game history API" for Evolution is a dead end. The only viable paths are:
1. User captures network traffic while playing (F12 → Network)
2. Build a manual tracker tool for the user to input results
3. Access through the casino's backend (e.g. bv88visa.com) with session cookies

## Cookie Bypass Attempts

### Cloudflare (bv88visa.com) — SUCCESSFUL
Cookies needed:
- `JSESSIONID` (Java session - main auth)
- `__cf_bm` (Cloudflare bot management)
- `__cflb` (Cloudflare load balancing)
- `_cfuvid` (Cloudflare visitor ID)

With these, curl passes Cloudflare and reaches the Angular SPA. API endpoints still blocked.

### Akamai (evo-games.com) — FAILED
Cookies provided by user:
- `bm_s` (Akamai Bot Manager)
- `bm_sv` (Akamai Bot Manager visitor)

Even with cookies, curl returns 403. Akamai uses TLS fingerprinting — bare curl can't fake browser TLS.

## Casino Frontend Analysis (bv88visa.com)

- **Framework**: Angular SPA (single-page application)
- **Base URL**: `/vn/vn` for Vietnamese content
- **Auth**: JSESSIONID cookie (Java backend)
- **CDN**: img.b5611vs.com (image assets)
- **Font**: Source Sans 3
- **PWA**: Apple touch icons at different sizes
- **API paths**: All under `/api/*` — all return Cloudflare 403 even with cookies
- **API endpoints tried**: /api, /api/v1, /api/game, /api/user, /api/evo, /api/evolution, /api/game/history, /api/history, /api/record, /api/report, /api/gameRecord, /api/getGameRecord, /api/user/gameRecord, /api/evolution/history

## Next Steps for Ice Fishing Access

1. User captures API requests from their browser while playing Ice Fishing (F12 → Network)
2. Use the cookie technique on bv88visa.com but find the actual SPA game launch URL
3. Try the `lobby_launch_id` from the user's original URL with fresh session cookies
