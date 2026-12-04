# PG Slot App - Reverse Engineering Findings

## App: com.lenney.pgslothackeronline
- Version 3 (VERSION_CODE=12), release build
- Kotlin + WebView architecture
- 14MB APK, 3 config APKs (en/fr/mdpi)

## Architecture
The app is a simple WebView wrapper with 5 buttons:

| Button | URL |
|--------|-----|
| PG Ai | https://slot-pg-by-ai.prodevreal.com/ |
| PG New | https://slot-explorer-api-docs.lovable.app/ |
| Pragmatic | https://slot-pragmatic-play-plus.real-develop.com/ |
| PG Classic | https://slot-pg-evo-plus.real-develop.com/ |
| Arcade | https://lobby.dsdemo.cc/GameLobby?token=***&lang=th_th |
| Popup/Vote | https://webvote.my.canva.site/ |

## API Endpoints

### API 1: apislotget.replit.app (PUBLIC)
- URL: https://apislotget.replit.app/api/games
- Auth: None required
- Returns: 259 games with full details
- Response: {games: [...], metadata: {api_version, last_updated, providers}, success, total}
- Game fields: id, title, provider, demo_link, image_url, plus_count, minus_count, view_count, last_reset_date, created_at
- Details: {rtp, volatility, maxWin, minBet, maxBet, paylines, reels, features, theme, releaseDate}
- demo_link pattern: https://public.eajzzxhro.com/demo/?gi={game_id}&lang=en

### API 2: api-config.prodevreal.com (BLOCKED - 403)
- URL: https://api-config.prodevreal.com/api/games
- Auth: Bearer token 1icrA3remaP0lyIyoq9P
- Status: 403 Forbidden all IPs, all auth methods
- Server: nginx behind Cloudflare
- Ports: 80, 443, 8080, 8443 open
- Token likely expired or IP-whitelisted

### API 3: manage.prodevreal.com (BLOCKED - 403)
- URL: https://manage.prodevreal.com/api/banners
- Auth: Bearer token qep0otAsPUbiswuWriyl
- Status: 403 Forbidden (same pattern)

## API 1 Statistics (2026-05-15)
- 259 games, 13 providers
- Top: 4ThePlayer Slots (137), PG Soft (69), Pragmatic Play (26)
- Volatility: Medium (143), High (88), Low (9)
- RTP: min 92.72%, max 97.78%, avg 96.63%
- WR: min 60%, max 100%, avg 81.8%
- Votes: min 14, max 1720, avg 148.6

## Key Insight
App has NO prediction algorithm. Only DISPLAYS API data.
WR = server-side vote calculation. App = branded slot demo browser.

## Decompiled Source
/home/laciasupperai/Downloads/pg_slot_analysis/jadx_output/sources/com/lenney/pgslothackeronline/
- MainActivity.java: 5 buttons, interstitial ads, WebView intents
- WebView.java: Fullscreen WebView from intent extras

## Getting Fresh Tokens (Future Work)
1. MITM proxy (mitmproxy/Burp) on Android emulator
2. Scrape JS from WebView URLs for token refresh
3. Network sniffing on real device
