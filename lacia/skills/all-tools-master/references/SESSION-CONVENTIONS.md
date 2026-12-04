# Session Conventions

## PG Slot Session (2026-05-17 → 2026-05-18)

### Known fake data sources
- v3 lenney, v5 game.pgslot, Javis PlayJavisSlot
- Fields: normalBet, levelBet, MaxBet, percent, playNow
- %/: dailySeed/calcBetChance → deterministic fake

### Known real data sources
- percentPlayerWinRate (plus/minus votes)
- Only verified from server response

### Public API dead ends
- apislotget.replit.app → minBet/maxBet EMPTY
- manage.prodevreal.com → 403
- api-config.prodevreal.com → 403
- apislotget.replit.app/votes → only votes+RTP

### Reverse eng priority
```
Target: catcher.play_street.pg
Pattern: find page_backref=gameID
Not path / Roulette → page_gameID
```

### Competitor observation
- slot-pg-evo-plus → calcFormula(5,99) = fake
- No PG app has real bet levels in public API

## Session 2023-10-18 (ecc.tools + aitmpl research)
- aitmpl: 1755 components (842 skills, 421 agents, 281 commands, 86 MCPs)
- ECC: 157 skills (Security 14, Developer 46, AI Eng 38, Research 13, Core 8)
- Created all-tools-master skill + skill_registry.json
- Created hermes-backup repo at /tmp/hermes-backup-repo
- GitHub: huuthanhvan3-svg/hermes-backup (chưa push — cần tạo repo + push)