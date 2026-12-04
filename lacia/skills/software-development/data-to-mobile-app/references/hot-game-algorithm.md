# Hot Game Algorithm

## Bayesian Win Rate
Adjust WR by sample size (shrink small samples toward prior):
```
bwr = (wr * votes + 2500) / (votes + 50)
```
Prior: 50% WR with weight 50. Games with <20 votes get significant shrinkage.

## Composite Score
```
score = (bwr/100 * 0.35) + (rtpScore * 0.25) + (volScore * 0.20) + (confidence * 0.20)
```
- bwr/100: normalized Bayesian WR
- rtpScore: max(0, min(1, (rtp-90)/10)) — normalized RTP
- volScore: {low:0.8, medium:1.0, high:0.6}
- confidence: min(votes/200, 1)

## PG Ai (Original Style)
Sort by: `bwr * min(votes/100, 1) * (rtp>=96.5 ? 1.2 : 1)`.
Filter: votes >= 30. Top 20.

## Ai Local (Custom)
1. Filter: rtp >= 96, votes >= 20
2. Each game gets:
   - wrScore = bwr/100
   - rtpScore = max(0, (rtp-95)/5)
   - volFit = medium?1 : low?0.7 : 0.5
   - confidence = min(votes/200, 1)
   - trend = min(votes/500, 1)
3. aiScore = wrScore*0.35 + rtpScore*0.25 + volFit*0.2 + confidence*0.15 + trend*0.05
4. AI reasons (badges): WR cao, RTP cao, Vol cân bằng, Dữ liệu lớn, Sample đủ, Giờ đẹp!
5. Sort by aiScore desc. Top 20.

## Deterministic Daily Algorithm (calcFormula)
See SKILL.md "Deterministic Daily Algorithm" section for full implementation.
Key: uses game index + current date as seed → different results each day.

## PG Classic Sub-Sections
- Hot Now: games where current VN time falls in their daily time range
- Feature Games: top 3 by score + playScore bonus
- High Winrate: top 10 by Bayesian WR
- Jackpot Frequency: top 10 by jackpotFreq
