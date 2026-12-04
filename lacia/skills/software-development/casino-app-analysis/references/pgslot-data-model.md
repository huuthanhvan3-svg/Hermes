# PG Slot APK Data Model & Random Bet Discovery

## Overview

The PG Slot Winrate APK (`com.game.pgslot`) has a complete Retrofit+OkHttp data pipeline, but **most of the UI's bet-level data is RANDOM**. Only winrate comes from the real API. This document traces the full data flow from API response to UI display.

## API Response Model: `ResponseGame`

Found at `com.game.pgslot.Model.ResponseGame.java`:

```java
public class ResponseGame {
    private String createDate;
    private String id;
    private String lastUpdate;
    private int minus;           // minus votes
    private String name;         // game name
    private int plus;            // plus votes
    private String imgLink;      // image URL
    private String demoLink;     // demo play URL
}
```

**No bet level data in the API response** — the API only returns:
- Game name, image, demo link
- plus/minus vote counts
- Dates

## Storage Model: `ImageGame`

Found at `com.game.pgslot.ImageGame.java`:

```java
public class ImageGame {
    private String img;
    private int <REDACTED>;  // ONLY real field: plus/(plus+minus)*100
    private String url;
}
```

Construction from API data (in `MainActivity.getAllSlot()`):
```java
double plus = (responseGame.getPlus() / (responseGame.getMinus() + responseGame.getPlus())) * 100;
list.add(new ImageGame(..., (int)plus, ...));
```

`<REDACTED>` = `plus / (plus + minus) * 100` — this is the ONLY real dynamic value.

## Display Model: `Game`

Found at `com.game.pgslot.Game.java`:

```java
public class Game {
    private int id;
    private String url;          // demo link
    private String img;          // image URL
    private int percent;         ← RANDOM (from SharedPref.random())
    private int playNow;         ← RANDOM (from SharedPref.random())
    private int faverite;         = 0 (always)
    private int percentPlayWin;  ← REAL (from ImageGame.<REDACTED>)
    private int normalBet;       ← RANDOM (from SharedPref.random())
    private int levelBet;        ← RANDOM (from SharedPref.random())
    private int MaxBet;          ← RANDOM (from SharedPref.random())
}
```

## The Random Generator: `SharedPref.random()`

Found at `com.game.pgslot.SharedPref.java` lines 181-191:

```java
public final int random() {
    // Generate base 1-100
    int base = shuffled(IntRange(1, 100)).last();
    
    if (1 <= base && base < 71) {     // 70% probability
        return shuffled(IntRange(1, 50)).last();     // return 1-50
    }
    // 30% probability
    return shuffled(IntRange(51, 99)).last();         // return 51-99
}
```

This produces random values:
- 1-50: ~70% of the time
- 51-99: ~30% of the time

## Data Construction Flow: `<REDACTED>.initList()`

```java
private final void initList() {
    // For each ImageGame from the API:
    for (ImageGame imageGame : SharedPref.INSTANCE.getList()) {
        listPercent.add(SharedPref.random());     // random 1-50 or 51-99
        listPlayer.add(SharedPref.random());      // random 1-50 or 51-99
    }

    // Create Game objects:
    for (int i = 0; i < SharedPref.INSTANCE.getList().size(); i++) {
        ImageGame imgGame = get(i);
        list.add(new Game(
            i,                               // id
            imgGame.getUrl(),                // demo link (real)
            imgGame.getImg(),                // image URL (real)
            listPercent.get(i),              // percent = RANDOM
            listPlayer.get(i),               // playNow = RANDOM
            0,                               // faverite = 0
            imgGame.<REDACTED>(),// percentPlayWin = REAL!
            SharedPref.random(),             // normalBet = RANDOM
            SharedPref.random(),             // levelBet = RANDOM
            SharedPref.random()              // MaxBet = RANDOM
        ));
    }
}
```

## Summary

| UI Element | Source | Real? |
|-----------|--------|-------|
| Game name | API ResponseGame.name | ✅ |
| Game image | API ResponseGame.imgLink | ✅ |
| Demo link | API ResponseGame.demoLink | ✅ |
| Win rate % | API plus/(plus+minus)*100 | ✅ |
| RTP | API details.rtp | ✅ |
| Volatility | API details.volatility | ✅ |
| Max win | API details.maxWin | ✅ |
| Percent / Chance Profit | SharedPref.random() | ❌ FAKE |
| Play Now | SharedPref.random() | ❌ FAKE |
| Normal Bet | SharedPref.random() | ❌ FAKE |
| Level Bet | SharedPref.random() | ❌ FAKE |
| Max Bet | SharedPref.random() | ❌ FAKE |
| Favourite | 0 (hardcoded) | ❌ FAKE |

## Key Lessons

1. **Never trust the app's UI at face value** — always verify data origin by reading decompiled source code (model constructors, data source methods).
2. **The real API has NO bet level data** — neither `api-config.prodevreal.com` nor `apislotget.replit.app` return bet amounts per game. minBet/maxBet fields are empty in all 259 games.
3. **`<REDACTED>.initList()` is the smoking gun** — it shows the exact construction of Game objects with random parameters.
4. **When the user asks "why can't we match the app?"**, decompile first and trace the data flow to see if the app's data is even real.
