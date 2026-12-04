---
name: github-research
description: "Clone, research, and extract value from GitHub repos. Workflow: clone → read code → reproduce results → propose direction → then code."
version: 1.0.0
author: Lacia
platforms: [linux]
metadata:
  hermes:
    tags: [github, research, clone, strategy, analysis]
---

# GitHub Repo Research Workflow

## Purpose
Systematically research GitHub repos to extract trading strategies, techniques, and insights.

## Workflow

### 1. Clone & Structure
```bash
git clone <repo_url>
find . -type f -name "*.py" | head -30
cat README.md
```

### 2. Code Reading Priority
1. README.md — Overview, results, methodology
2. config/ — Parameters, settings
3. src/strategy.py or main.py — Core logic
4. src/data_* — Data pipeline
5. src/train_* — Training logic

### 3. Trading-Repo Specific Checks
For trading repos, after reading source code, ALWAYS:
- Check exchange API integration (Binance/Bybit/etc) and fee assumptions
- Verify risk management exists (SL, TP, position sizing, drawdown limits)
- Check if fees/slippage are modeled in backtest
- Look for position sizing logic (fixed % vs risk-based vs Kelly)
- Identify the edge thesis (market regime, indicator, pattern)
- Count lines of risk code vs core strategy code

### 4. Run Your Own Backtest (CRITICAL)
- Never trust repo's claimed results. Always backtest on YOUR data.
- Use consistent timeframe (15m), capital ($5,000), fee (0.04%), leverage (3x)
- Compare against your baseline (SMC 15m) — not just buy-hold
- Check: does the strategy ACTUALLY add value over a simple rule-based approach?
- Time spent backtesting a new strategy = time NOT spent optimizing your best one

### 3. Reproduction Check (CRITICAL — User-Enforced Rule)
- **Reproduce EXACTLY first** — Run the original code AS-IS before ANY modification. User explicitly stated: "làm theo bản gốc cho anh. xong từ đó mới nghĩ thêm". This means:
  - Use the EXACT parameters and data from the README
  - No hybridization with other approaches
  - No "improvements" before baseline verification
  - Only after confirming the baseline, propose changes
- Compare claimed results vs actual reproduction
- Document the delta between claimed and actual results

### 4. Value Extraction
- What's the core innovation?
- What parameters matter most?
- What are the limitations?
- How does it compare to current approach?

### 5. Direction Proposal
- What can be improved?
- What's missing?
- How to adapt to current project?
- What's the risk/reward?

## Key Pitfalls
- **Don't modify before understanding** — Read fully first
- **Don't assume code works** — Verify by running
- **Don't skip README** — Contains critical context
- **Don't over-engineer** — Extract the 20% that gives 80% value

## Output Format
```
=== REPO: <name> ===
Purpose: <one line>
Key Innovation: <core idea>
Results: <claimed vs actual>
Limitations: <what's missing>
Proposal: <how to use this>
```
