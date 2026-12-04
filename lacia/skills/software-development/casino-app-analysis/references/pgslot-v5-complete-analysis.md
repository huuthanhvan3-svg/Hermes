# PG Slot v5 Complete Analysis (2026-05-17)

## APK Details
- **Package**: `com.game.pgslot`
- **APK Path**: `~/Downloads/PG - SLOT PG <REDACTED>.apk`
- **Size**: 9MB
- **JADX Output**: `/tmp/jadx_winrate5/`
- **Decompiled Files**: 21 Java files
- **Developer**: 2D Game Developer (different from v3 `com.lenney.<REDACTED>`)

## Key API Endpoints (same as v3)
| URL | Auth |
|-----|------|
| `https://manage.prodevreal.com/api/banner-list?` | Bearer `<REDACTED>` (DEAD 403) |
| `https://api-config.prodevreal.com/api/pg/slot-games` | Bearer `<REDACTED>` (DEAD 403) |

## Data Flow (Key Finding)

### API Layer
`GitHubService` interfaces (in MainActivity.java):
```java
service = new Retrofit.Builder()
    .baseUrl("https://manage.prodevreal.com")
    .<REDACTED>(<REDACTED>.create())
    ...
    
serviceImage = new Retrofit.Builder()
    .baseUrl("https://api-config.prodevreal.com")
    .<REDACTED>(<REDACTED>.create())
    ...
```

API returns game data including `plus_count`, `minus_count`, `imgLink`, `name`, `demoLink`.

### ImageGame.java Model
Fields: `img`, `<REDACTED>`, `url`
- `<REDACTED>` = `plus/(plus+minus)*100` (REAL, from API)
- Stored in `SharedPref.getList()` — populated from API

### Game.java Model
Constructor: `Game(id, url, img, percent, playNow, faverite, <REDACTED>, normalBet, levelBet, MaxBet)`

### <REDACTED>.initList() — THE KEY FUNCTION
```java
for (ImageGame imageGame : SharedPref.INSTANCE.getList()) {
    listPercent.add(Integer.valueOf(SharedPref.INSTANCE.random()));    // FAKE percent
    listPlayer.add(Integer.valueOf(SharedPref.INSTANCE.random()));     // FAKE playNow
}
for (Object obj : SharedPref.INSTANCE.getList()) {
    Game game = new Game(
        i, url, img, 
        intValue,                                           // percent = FAKE (random)
        num2.intValue(),                                    // playNow = FAKE (random)
        0,                                                  // faverite = HARDCODED 0
        imageGame2.<REDACTED>(),               // REAL plus/minus votes!
        SharedPref.INSTANCE.random(),                       // normalBet = FAKE (random)
        SharedPref.INSTANCE.random(),                       // levelBet = FAKE (random)
        SharedPref.INSTANCE.random()                        // MaxBet = FAKE (random)
    );
}
```

### SharedPref.random() Implementation
```java
val random = Random.nextInt(1, 100)
if (random < 70) return Random.nextInt(1, 50)    // 70% chance: 1-50
else return Random.nextInt(51, 100)               // 30% chance: 51-99
```

### <REDACTED>.java — Display
Shows from Intent:
- `percent` → tvChanceProfit (Win Rate %) → FAKE
- `<REDACTED>` → tvPlayGotProfit (Player win %) → from percentPlayWin
- `<REDACTED>` → tvPlayer (Players online) → FAKE
- `normal` → tvNormalProfit (Normal bet %) → FAKE
- `<REDACTED>.Param.LEVEL` → <REDACTED> (Bet level %) → FAKE
- `max` → tvMaxProfit (Max bet %) → FAKE

### PlayJavisSlot.java — Auto Play Bot
- 3 progress bars: redPg, greenPg, bluePg
- 3 labels: tvRed, tvGreen, tvBlue
- ALL values from `RangesKt.random(new IntRange(0, 100), Random.Default)` — 100% RANDOM
- If random < 60 → "bad" label, else → "good" label
- Countdown from 5 (count=5), shows animation + progress bar
- No API calls during auto-play

## Verdict
**100% FAKE.** Same as v3. No bet level data exists anywhere. The only real field is `<REDACTED>` from API votes.
