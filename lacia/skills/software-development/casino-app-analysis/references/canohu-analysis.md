# Cá Nổ Hủ / canohu.to Analysis (2026-05-16)

## Overview
- **Game**: Cá Nổ Hủ (Vietnamese: Fish + Slot game)
- **Domain**: https://canohu.to (web game, Cocos Creator JS engine)
- **Status**: FULLY EXPLOITABLE — No encryption, pure JS WebSocket
- **Login**: `nodl2049` / `Zxc12345` (UserID: 1041465, Nick: Dr.Stone49)
- **Balance on login**: Gold=0, Diamond=0

## Infrastructure

| Component | Endpoint | Notes |
|---|---|---|
| CDN/Static | `https://canohu.to` | Cocos Creator assets, JS bundles |
| WebSocket Game Server | `wss://server-ca3d.com:8443` | Colyseus protocol (primary) |
| HTTP API Server | `http://207.148.121.241:6999/api/...` | Jetty Java, REST endpoints |
| Payment Server | `http://207.148.121.241:8899/api/...` | Recharge endpoint |
| Momo Server | `http://45.32.102.131:5588/api/...` | Mobile wallet payments |
| Native App | `ws://server-ca3d.com:8080` | Non-WebSocket app port |
| Game Server IP | `45.32.121.157` | Vultr Singapore VPS |
| Captcha | `https://server-ca3d.com:8443/getCapt` | Session-based captcha |

## Telegram Bot Ecosystem
- **@playnow_cnh_bot** — Instant play link generation
- **@verify_sdt_bot** — Phone number verification
- **@changepass_cnh_bot** — Password change/reset

## Social Channels
- Telegram Group: `https://t.me/+9PCfBeokB_k2YmU1`
- Facebook: `https://www.facebook.com/gamebancanohu1`
- APK Download: `https://canohu.to/canohu.apk`

## Key Findings

### 1. CRITICAL: Unencrypted HTTP API Access
- `http://207.148.121.241:6999/api/B_REQUEST_BANK_LIST` — returns 56 Vietnamese banks, NO AUTH REQUIRED
- This is an information disclosure: bank account details for deposits exposed

### 2. Colyseus WebSocket — Full Game Access
- Protocol: Colyseus (Node.js game server framework)
- Authentication: `client.join("lobby_room", {t:0, us, pw, os:"web"})`
- 57+ commands available after login
- Real-time game data feed (bets, jackpots, balance updates)

### 3. Game Economy
- **Gold**: 100K gold = 10K VND (rate x10)
- **Diamond**: 10K VND = 850 diamonds
- **KC**: 5000 KC = 500K gold (exchange rate)
- **Bet ranges**: Min=5, Max=100 (for standard games)
- **Cost per bet**: 30 KC for basic games, 5000 gold for type-4 games

### 4. Deposit Options
67 tiers ranging from 10K VND → 100M+ VND, rate ~10 gold/VND

### 5. Game Types
- `gt:32` — Slot machine (most active, multi-player)
- `gt:54` — Secondary game
- `VongQuayKC` — Lucky wheel (costs diamonds)
- Mini-games: NgoKhong, NeKo, TruTien, DieuThuyen, RungRam

### 6. Provably Fair System
- Games use MD5 hash for round verification
- `startGameMD5` → `{round, MD5, time}` — client checks result against hash
- `andGameMD5` → `{view: "[3,1,4]"}` — game result after commitment

### 7. Fish Game Protocol
The fishing sub-game uses dedicated commands separate from the slot games:
- `joinFishRoom` — enter a fishing room
- `ChangeGunFish` — switch weapon/gun type
- `GunAtack` — fire at fish
- `FishColision` — fish hit collision event
- `CreatFish` — server spawns fish with position/type
- `IceAllFish` — freeze all fish (special item)
- `SetTimeFishEffect` — time-limited effects
- `TakeGunSpecial` / `UsingGunSpecial` — special weapons
- `InfoFishRoom` — room state
- `NotFindFish` — failed shot notification

These commands are sent through the `lobby_room` Colyseus room after joining via `room.send('joinFishRoom', {r: roomId})`. Fish IDs and hit detection are server-side validated.

## Attack Surface

### A. HTTP API Exploitation
The HTTP API server at port 6999 has CORS/access issues but responds:
- Bank list: public, no auth
- Active banks: needs session auth (returns `Wrong UsserPass`)
- Pay endpoints: need API key + signature
- Captcha: `/getCapt` returns session

### A1. Raw WebSocket Login (Colyseus Bypass)
When the official Colyseus.js client throws `invalid method` (error 4210 with `client.joinOrCreate()`), or `client.join()` also fails, try a **raw WebSocket** connection sending a JSON login directly:

```javascript
const WebSocket = require('ws');
const ws = new WebSocket('wss://server-ca3d.com:8443/');

ws.on('open', () => {
  // Send login directly as raw JSON (not Colyseus message format)
  ws.send(JSON.stringify({
    t: [{'t': 0, 'us': username, 'pw': password, 'os': 'web'}],
    k: 'login'
  }));
});

ws.on('message', (data) => {
  const msg = JSON.parse(data.toString());
  console.log('RECV:', JSON.stringify(msg));
});
```

This works because the canohu.to WebSocket server accepts **both** Colyseus protocol messages AND raw JSON commands. When Colyseus fails, the raw path is a reliable fallback.

**Key difference from Colyseus client:**
- Colyseus client: expects `{t:0, us, pw, os:"web"}` wrapped in room join protocol
- Raw WS: login is sent as `{k: "login", t: [{t:0, us, pw, os:"web"}]}` — direct command dispatch

Room commands (after login) still use the Colyseus room format for game/slot interactions, but config queries, balance, and non-game actions work through raw WS.

### B. Colyseus Admin/Backdoor
Check for Colyseus playground at path `/` or `/colyseus`. The server rejected our `joinOrCreate` method — likely a custom fork/older version.

### C. Account Takeover
- Password change Telegram bot: @changepass_cnh_bot
- Phone verification bypass via @verify_sdt_bot rate limits
- Guest/bot accounts can register without phone (`isBot: true`)

### D. API Key Exposure
Source code has placeholder `your_api_key_here` — production key might be hardcoded in compiled JS or injected at build time. Check concatenated/obfuscated strings in bundle.

## Script Assets
- `/home/laciasupperai/Downloads/canohu_client.js` — monitoring client
- `/home/laciasupperai/Downloads/canohu_scanner.js` — full config dumper
- `/home/laciasupperai/Downloads/canohu_exact.js` — deposit config extractor
- `/home/laciasupperai/Downloads/canohu_fish.js` — fish room probe
- `/home/laciasupperai/Downloads/canohu_full_data.json` — 24KB extracted config
- `/home/laciasupperai/Downloads/canohu_exact_data.json` — shop + deposit config
- `/home/laciasupperai/Downloads/colyseus_login.js` — basic login test

## Compared to BY88
BY88: cocos2d native APK + encrypted Lua + AES TCP = HARD (needs Android)
canohu.to: Cocos Creator web + Colyseus JS = EASY (full access from browser/Node)
