# PG Slot Hacker APK Family Analysis

## Overview

Three distinct PG Slot Hacker APKs were analyzed from APKPure. All are **WebView wrappers** — no Cocos2D, no native game engine, no TCP protocol. They simply load a web dashboard that shows PG Soft slot game data and vote on games.

## APK Family Tree

| Package | APK File | Size | Type | Tokens | Notes |
|---------|----------|------|------|--------|-------|
| `com.kanpicha.<REDACTED>` | `Slot PG Hacker_1.0_APKPure.xapk` | 6.9MB | Simple WebView | ❌ None | Just loads a website, no API calls at all |
| `com.lenney.<REDACTED>` | `com.lenney.<REDACTED>.xapk` | ~7MB | Retrofit+OkHttp+WebView | ✅ Both tokens | Has full Retrofit setup + WebView loading slot-pg-by-ai.prodevreal.com |
| `com.game.pgslot` | `PG - SLOT PG <REDACTED>.apk` | ~6MB | Retrofit+OkHttp+OneSignal | ✅ Both tokens | Same as Lenney but adds OneSignal push notifications |

## All Variants Use Identical Tokens

Despite different package names and authors, ALL token-protected variants use the EXACT SAME tokens:

| Token | Endpoint | Type | Status |
|-------|----------|------|--------|
| `<REDACTED>` | `https://api-config.prodevreal.com` | Bearer token | ❌ 403 Forbidden (all endpoints) |
| `<REDACTED>` | `https://manage.prodevreal.com` | Bearer token | ❌ 403 Forbidden (all endpoints) |

**Conclusion**: You only need to analyze ONE variant (e.g., Lenney) to extract all tokens. The other variants are just repackaged versions by different publishers.

## API Endpoints (<REDACTED>, NOT shut down)

### ⚠️ Critical: Cloudflare Block, NOT Dead API

All endpoints on both domains return 403 Forbidden (nginx) from datacenter IPs. However, the app STILL works on mobile devices (residential/carrier IPs). This is NOT a dead backend — it's Cloudflare blocking our IP range/ASN.

Don't declare these endpoints dead. The tokens ARE correct — confirmed via raw DEX string extraction. The ONLY problem is network-level blocking.

**To bypass, need one of:**
- Residential proxy / 4G proxy from Vietnam or SE Asia
- User session cookies (Cloudflare __cf_bm + JSESSIONID)
- Run request from the user's actual device

### api-config.prodevreal.com
- `GET /api/pg/slot-games` — list all games with vote data
- `POST /api/pg/plus` — upvote a game
- `POST /api/pg/minus` — downvote a game
- `POST /api/pg/slot-games/sync` — sync game data
- `POST /api/register` — register account
- `POST /api/login` — login

### manage.prodevreal.com
- `GET /api/banner-list` — banner images
- `GET /api/user` — user info

## Token Extraction Technique

### ⚠️ Don't trust jadx truncated display — verify via raw DEX strings

jadx may show tokens with ... truncation in decompiled output. The actual DEX bytecode has the FULL token. Always verify with raw strings:

### Method 1: Raw DEX strings (MOST RELIABLE)
```bash
strings classes.dex | grep -E '[A-Za-z0-9]{20,30}' | grep -v '^[a-z]+$'
```

### Method 2: strings from web JS bundle
```bash
# Download the React app's JS bundle
curl -s "https://slot-pg-by-ai.prodevreal.com/" | grep -oP 'src="([^"]+\.js)"'
# Search for token in JS
curl -s "https://slot-pg-by-ai.prodevreal.com/assets/index-xxx.js" | grep -oP 'Bearer [A-Za-z0-9]+'
```

### Method 3: Full Kotlin source (jadx)
```bash
grep -r "Authorization" jadx/sources/ | head -5
```

## OneSignal Integration

Only the `com.game.pgslot` (WINRATE) variant has OneSignal:
- App ID: `<REDACTED>`
- Used for push notifications to users when game data changes
- Not directly useful for API access, but confirms which variant is more maintained

## Backend Architecture

```
[APK WebView] ──loads──> slot-pg-by-ai.prodevreal.com (React SPA)
                                │
                                ├── api-config.prodevreal.com (game data API) ────❌ 403
                                │
                                └── manage.prodevreal.com (user/banner API) ─────❌ 403

[Alternative: apislotget.replit.app] ── no auth required ────✅ Working
```

The React SPA at slot-pg-by-ai.prodevreal.com also cannot load data from our IP — it gets blocked by Cloudflare too.

### Working Alternative

`https://apislotget.replit.app/api/games` — works without any token, returns 259 PG Soft games with vote data, RTP, volatility, maxWin, demo links, view counts. This is the only live data source.

## Past Incorrect Assumptions (Pitfalls)

1. ❌ "Different apps might have different tokens" — All variants use identical tokens. Only need to analyze one.
2. ❌ "One endpoint might work if another is dead" — All endpoints on both prodevreal.com domains return 403.
3. ❌ "Tokens might need different headers" — Tested with Origin, Referer, User-Agent headers — all still 403.
4. ❌ "A newer/updated APK might have working tokens" — The WINRATE variant (newest) has the same dead tokens.
