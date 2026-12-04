# PG Slot Classic UI — Full Feature Reference

## Tab Structure
| Tab | Data | Sort |
|-----|------|------|
| 🏆 Vote | All providers, grouped by volatility | composite score desc |
| 🎮 PG Classic | PG Soft only | playScore * 0.6 + avgBet% * 0.4 desc |
| 🎰 PP Game | Pragmatic Play only | playScore * 0.6 + avgBet% * 0.4 desc |
| 🤖 PG Ai | PG Soft, min 30 votes | WR * min(votes/100,1) * RTPbonus desc |
| 🧠 Ai Local | PG Soft, RTP≥96%, min 20 votes | Bayesian score desc |

## Classic Tab Sub-Sections
All 4 use the same filter criteria; only the sort changes:

| Section | Sort Key | Count |
|---------|----------|-------|
| 🔥 Hot ngay bây giờ | playScore * 0.6 + avgBet% * 0.4 | top 5 |
| 🎯 Feature Games | compositeScore + playScore/100*0.3 | top 3 |
| 📈 High Winrate | Bayesian WR | top 10 |
| 💎 Jackpot Frequency | jackpotFreq | top 10 |

## 4 Bet Levels (per game card)
| Level | Chance Field | VND Amount |
|-------|-------------|------------|
| Default | `betFollow` (calcBetChance idx,1) | L1 = 0.4k |
| Min | `betMin` (calcBetChance idx,3) | L10 = 4k |
| Medium | `betMed` (calcBetChance idx,2) | L20 = 40k |
| Max | `betMax` (calcBetChance idx,4) | L26 = 1000k |

Color thresholds: ≥70% = gold, 45-69% = orange, <45% = muted.

## Sort Rule (CRITICAL)
Do NOT sort hot-now games by playScore alone. A game in the right time slot with low bet percentages should NOT rank above better games. Use:
```javascript
.sort((a, b) => {
  const avgA = (a.betFollow + a.betMin + a.betMed + a.betMax) / 4;
  const avgB = (b.betFollow + b.betMin + b.betMed + b.betMax) / 4;
  return (b.playScore * 0.6 + avgB * 0.4) - (a.playScore * 0.6 + avgA * 0.4);
})
```

## Provider Filtering
- PG Classic: `g.title.includes('PG Soft') || g.prov === 'PG Soft'`
- PP Game: `g.prov.includes('Pragmatic')`
- API provider labels for PG Soft games: 'PG Soft' (69), '4ThePlayer Slots' (137), '1spin4win Slots' (1)
- Pragmatic Play: exact provider match

## CORS
`apislotget.replit.app/api/games` returns:
```
access-control-allow-origin: https://USER.github.io
access-control-allow-credentials: true
```
Allows PWAs on GitHub Pages to fetch directly.

## User Preferences (Critical)
- Lead with action, not explanation (short Vietnamese, direct commands)
- NEVER fabricate data — only show what's verified
- If bet amounts are unknown, show only % chances (like the original app)
