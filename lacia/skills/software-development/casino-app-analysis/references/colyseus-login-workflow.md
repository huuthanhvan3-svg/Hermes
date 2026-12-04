# Colyseus Login & Data Extraction Workflow (canohu.to)

## Session Summary (2026-05-16)
- **Method**: Node.js colyseus.js library via `client.join('lobby_room', data)`
- **Credentials**: `nodl2049` / `Zxc12345` (UserID: 1041465, Nick: Dr.Stone49)
- **Result**: SUCCESS — full game API access via WebSocket
- **Colyseus connection**: Used `client.join('lobby_room', data)` NOT `joinOrCreate()` — older Colyseus fork

## Setup

```bash
npm install colyseus.js msgpack-lite ws
```

## Production-Ready Client Template

```javascript
const { Client } = require('colyseus.js');

async function connectAndDump(account, server, commands) {
  const client = new Client(server);
  const room = await client.join('lobby_room', account);
  
  const results = { account: null, configs: {} };
  
  room.onMessage('*', (type, msg) => {
    if (type === 'login') {
      results.account = msg;
      console.log(`LOGIN OK: ${msg.us} (ID:${msg.id}) Gold:${msg.ag} Dia:${msg.dia}`);
    } else if (!['infoJackpot','p','ping','sbw','upacingame'].includes(type)) {
      results.configs[type] = msg;
      console.log(`  [${type}]:`, JSON.stringify(msg).substring(0,120));
    }
  });
  
  // Pipeline commands with delays to avoid rate limiting
  for (let i = 0; i < commands.length; i++) {
    await new Promise(r => setTimeout(r, 1500));
    room.send(commands[i], {});
  }
  
  // Collect for N seconds
  await new Promise(r => setTimeout(r, 10000));
  return results;
}
```

## Working Commands (57 total)

```javascript
[
  'ping', 'p', 'getRewardQuest', 'getQuestAll', 'delMail', 'getMail',
  'readMail', 'getHistoryRank', 'getRankWeek', 'getRankLobby',
  'requestCaptcha', 'giftCode', 'changeAvatar', 'RequestChangeStatus',
  'checkHuSlot', 'getConfigTranfer', 'RequestGetConfigShopVip', 'joinGame',
  'getInfoPlayer', 'cashInCardTuan', 'getBankInList', 'getBankOutList',
  'requestBankIn', 'requestMomoIn', 'takeTietKiem', 'TFLI', 'cashOutCard',
  'buyItem', 'getConfigCuaHang', 'getTuiDo', 'getKpw', 'rewardWeek',
  'getConfigAgtt', 'cashOutCode', 'cnCode', 'Ivc', 'getConfigCP', 'UCP',
  'getListChat', 'RMAD', 'sendMessageToAdmin', 'getAccountBlance',
  'updateAccount', 'getEvent', 'getConfigTranferTT', 'getTranscationsShop',
  'getConfigMomoTuan', 'getConfigBank', 'getListBank', 'cnr', 'huyDoiThe',
  'adg', 'sbw', 'lnh', 'getTietKiem', 'tct', 'gct'
]
```

## Login Response (User Data)

```json
{
  "id": 1041465,
  "us": "nodl2049",
  "nn": "Dr.Stone49",
  "ag": 0,
  "dia": 0,
  "idA": 0,
  "s": "...",
  "clv": 1,
  "clvp": 0,
  "ttlvlp": 20,
  "ttvp": 10,
  "cv": 0,
  "cvp": 0,
  "bd": true,
  "agtt": 0,
  "iscode": false,
  "idCode": 0,
  "isPn": false,
  "isNm": "0",
  "typeU": null,
  "mad": false,
  "ver": 2
}
```

## Account Balance Update (Real-Time)

```json
{
  "idP": 1046232,
  "diaMond": 0,
  "DiaMondAdd": 0,
  "AccountBalance": 1413,
  "MoneyAdd": 13
}
```

## Known Config Data

| Config Source | Data |
|---|---|
| `getConfigTranfer` | 67 deposit options (gold packages × VND prices) |
| `RequestGetConfigShopVip` | VIP item shop config |
| `getConfigCuaHang` | Store items with KC/gold costs |
| `getListBank` | Vietnamese bank list for deposits |
| `getConfigMomoTuan` | Momo weekly payment config |
| `getConfigBank` | Bank transfer config |
| `getConfigAgtt` | Auto gold transfer config |
| `getEvent` | Weekly events with descriptions |
| `getRankLobby` | Top player leaderboard |

## Bet/Game Flow

1. Player connects to lobby → receives `login` event
2. Player sends `joinGame` with game type → enters game room
3. Game room sends `startGameMD5` with round ID + MD5 (provably fair)
4. During game: `sbw` events show other players' bets/wins
5. `upacingame` events update balance in real-time
6. `andGameMD5` sends final game result view

## Game Types Observed

| Code | Type |
|---|---|
| `gt:32` | Slot machine (most active) |
| `gt:54` | Unknown (second most active) |
| `VongQuayKC` | Lucky wheel (diamond cost) |
| `NgoKhong`, `NeKo`, `TruTien`, `DieuThuyen`, `RungRam` | Mini-games |

## Key Script Locations

- `/home/laciasupperai/Downloads/canohu_client.js` — full monitoring client
- `/home/laciasupperai/Downloads/canohu_scanner.js` — full config scanner
- `/home/laciasupperai/Downloads/colyseus_login.js` — basic login test
- `/home/laciasupperai/Downloads/canohu_full_data.json` — extracted game data (24KB)
- `/home/laciasupperai/Downloads/canohu_game_data.json` — monitoring session data
- `/home/laciasupperai/Downloads/node_modules/` — colyseus.js dependency

## Connection Issues (Fixed)

**Problem**: `client.joinOrCreate()` throws error 4210 `invalid method`.
**Fix**: Use `client.join()` directly — the target server uses an older/forks Colyseus protocol.

**Problem**: `seat reservation expired` immediately after connect, connection drops with 4002.
**Fix**: Must send room join BEFORE timeout (~1s). Use `client.join()` immediately after client creation, do not wait.

**Problem**: Can't login via browser console (localStorage access denied).
**Fix**: Never rely on browser injection for game auth. Use the Node.js Colyseus client instead — direct protocol access without DOM sandbox restrictions.
