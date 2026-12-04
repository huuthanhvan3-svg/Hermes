# PG Slot — gRPC Lobby API & Token Analysis

## Session: 2026-05-17 — lobby_js.js reverse engineering

### Endpoints discovered (grpc-web binary)

| Endpoint | Auth required | Notes |
|---|---|---|
| `GetBanners` | ❌ | Returns banner image paths per locale |
| `GetMarquees` | ❌ | Returns marquee/notification text per locale |
| `GetToken` | ✅ | Returns token (LOGIN_FAILED with empty) |
| `CheckToken` | ✅ | Validates token (requires token field) |
| `GetLobbyGameList` | ✅ | Returns game list with bet options |
| `GetGameList` | ✅ | Similar to GetLobbyGameList |
| `GetGameUrl` | ✅ | Returns game launch URL |
| `Balance` | ✅ | Returns account balance |
| `GetEventLangList` | ❌ | Bonus event descriptions |
| `GetDescLangList` | ❌ | Bonus event descriptions (long) |
| `TokenAuth` | ✅ | Alternative auth via TokenReq |

### Protocol

- Transport: **gRPC-web binary** (NOT gRPC-web-text)
- Content-Type: `application/grpc-web+proto`
- Body framing: `[1B flags=0][4B big-endian msg_len][protobuf message]`
- Response: one or more frames in same response body
- Response metadata: `grpc-session` header on success (sets session cookie)

```
POST /frontend.Members/GetBanners HTTP/1.1
Content-Type: application/grpc-web+proto
X-User-Agent: grpc-web-javascript/0.1
X-Grpc-Web: 1

[0x00][0x00 0x00 0x00 0x06][empty protobuf msg]
```

### Protobuf message structures (from lobby_js.js)

**MemberLoginReq** (CheckToken/GetGameUrl input):
```
field 1  : token         (string)
field 3  : password      (string)
field 5  : agentAccount  (string)
field 6  : agent         (string)
field 10 : memberId      (string)
field 41 : loginIp       (string)
field 42 : loginInfo     (string)
field 50 : gameId        (string)  ← key field for game-specific requests
field 64 : minBet        (int64)
field 65 : maxBet        (int64)
field 69 : level         (string)
field 70 : customMessage (string)
```

**TokenReq** (TokenAuth input):
```
field 1  : token         (string)
field 41 : loginIp       (string)
```

**MemberRes** (CheckToken response):
```
field 2  : result        (BaseResult code/message)
field 3  : token         (string)
field 69 : level         (string)
field 82 : minBet        (int64)  ← BET LEVEL DATA
field 83 : maxBet        (int64)  ← BET LEVEL DATA
```

**CurrencyRatio** (bet options structure from config API):
```
field 16 : ratio         (double)   — exchange rate
field 28 : name          (string)   — currency name
field 52 : maxValue      (int64)    — max value
field 55 : minValue      (int64)    — min value
field 62 : bonusEventId  (string)   — bonus event linked
field 66 : minBet        (double)   ← minimum bet for this currency tier
```

### Known failure: GetToken/CheckToken/GetLobbyGameList

All auth-protected endpoints return `LOGIN_FAILED` when called with token strings directly:

```python
# This FAILS — token is not a session credential
body = encode_str_field(1, '1icrA3remaP0lyIyoq9P')
# → LOGIN_FAILED
```

Root cause: `MemberLoginReq` field 1 (`token`) is NOT an API key. It's a **session token obtained from prior login**. The real flow:

1. User opens `https://lobby.dsdemo.cc/GameLobby` in browser
2. App calls `CheckToken` or `TokenAuth` internally with stored session
3. Server returns `grpc-session` header → stored as cookie
4. Subsequent requests carry `grpc-session` → authenticated

**To get a valid session:** Open the lobby URL in browser and let it run. The session is browser-local. No way to bootstrap externally without valid account credentials.

### What this session DID NOT find

- Bet level options (minBet/maxBet per game) — not accessible without valid session
- `GetLobbyGameList` response structure — same LOGIN_FAILED
- Game detail API response — CheckToken/GetGameUrl blocked
- Population of `games_data.json` bet fields — all empty in API response
- TokenAuth working with any known token — no success

### Files from this session

```
/home/laciasupperai/Downloads/pg_slot_analysis/
├── lobby_js.js                      (2.3MB — gRPC web JS bundle)
├── analyze_lobby.py                 (extracts API routes from JS)
├── analyze_js.py                    (fetches JS bundles from web hosts)
├── jadx_output/sources/com/lenney/   (APK decompile)
├── source_output/sources/com/lenney/ (APK decompile alt)
├── games_data.json                  (259 games from apislotget, bet fields EMPTY)
├── pg_by_ai_games.json              (108 games from vote API)
├── ANALYSIS_REPORT.md               (earlier analysis)
└── references/lobby-grpc-analysis.md  ← this file
```
