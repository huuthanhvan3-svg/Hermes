# PG Slot Pro Project Structure

## Two Codebases

This project has TWO copies that must stay in sync:

### 1. Local Development (`pg_slot_app/`)
- Path: `/home/laciasupperai/pg_slot_app/`
- Android WebView project (Gradle + MainActivity.java)
- Assets: `/app/src/main/assets/index.html` (main UI)
- Local APK build: debug at `app/build/outputs/apk/debug/app-debug.apk`
- **Build command**: `JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64 ./gradlew assembleDebug`
- Used for: Android APK builds, local testing

### 2. Deployed / Live (`pg_dashboard/`)
- Path: `/home/laciasupperai/pg_dashboard/`
- GitHub repo: `huuthanhvan3-svg/pg-slot-pro`
- Live URL: `https://huuthanhvan3-svg.github.io/pg-slot-pro/`
- This is what real users see. Served via GitHub Pages.
- Contains: `index.html`, `manifest.json`, `sw.js`, `pg-slot-pro.apk` (downloadable)
- **Push**: `cd /home/laciasupperai/pg_dashboard && git add -A && git commit -m "msg" && git push`
- **Deploy note**: GitHub Pages auto-serves from the `master` branch root.

### Duplication Risk
Bug fixes must be applied to BOTH copies — they have diverged over time. The local dev copy may have changes that the deployed copy doesn't, and vice versa.

**Always check both**: Before declaring a bug fixed, verify in both `/home/laciasupperai/pg_slot_app/app/src/main/assets/index.html` AND `/home/laciasupperai/pg_dashboard/index.html`.

## Key Differences (as of 2026-05-16)

| Feature | Local (pg_slot_app) | Deployed (pg_dashboard) |
|---------|-------------------|-----------------------|
| BET_LEVELS array | Not present | Present (26 levels, VND) |
| card() bet display | Fake % only | Real VND from BET_LEVELS |
| aiCard() | 3 levels, fake % | 3 levels, fake % (NOT synced yet) |
| Tabs | Vote, Classic, Ai, AiLocal | Classic, Vote, PP Game, PG New, Ai, AiLocal |
| Footer | Timer + game count | APK download link + iOS instructions |
| Refresh | 30s | 10s |
| Default tab | Vote | Classic |
| maxBet unused var | Present | Present |
| Card CSS | Simple | Enhanced: borders, shadows, pct-df |
| Header | "PG Slot Pro · Hot Game Intelligence" | "PG Slot Pro · Tool by Hữu Hạo" |

## GitHub Operations

### Push changes
```bash
cd /home/laciasupperai/pg_dashboard/
git add -A
git commit -m "fix: description"
# Use execute_code to push with token:
```
```python
import subprocess
r = subprocess.run(
  ["git", "push", f"https://huuthanhvan3-svg:TOKEN@github.com/huuthanhvan3-svg/pg-slot-pro.git", "master"],
  capture_output=True, text=True, cwd="/home/laciasupperai/pg_dashboard/")
print(r.stdout, r.stderr)
```

### Sync local changes to deployed
After fixing `pg_slot_app/` assets, also apply same fix in `pg_dashboard/`:
```bash
cp /home/laciasupperai/pg_slot_app/app/src/main/assets/*.html /home/laciasupperai/pg_dashboard/
# Then verify diffs don't overwrite deployed-specific features (BET_LEVELS, APK download link, etc.)
```

## Common Fix Pattern: Inconsistent Render Functions

The most common bug is inconsistency between `card()` and `aiCard()`:
- card() renders Vote, Classic, PP Game tabs
- aiCard() renders Ai, AiLocal tabs

Both must produce identical bet-level UI. Checklist:
- [ ] Same number of bet boxes (4: Default/Min/Medium/Max)
- [ ] Same thresholds (>=70/>=45/<45)
- [ ] Same demo-link template (both include bet.pct and bet.spins)
- [ ] No unused variables (`const maxBet`) in either function
- [ ] BET_LEVELS used in both (not just card())
