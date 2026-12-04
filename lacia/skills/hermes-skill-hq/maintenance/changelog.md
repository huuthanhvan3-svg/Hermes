---
title: Changelog
description: History of changes to hermes-skill-hq. Newest entries first.
---

# hermes-skill-hq Changelog

All notable changes to this knowledge base are documented here.

## [2026-05-06] — v4.2.0 Token Performance + Documentation Fixes

### Fixed
- **Hard-stop Navigator rule** (SKILL.md): Agents now stop at first match instead of reading all sources in sequence. Added explicit "stop here if match found" to Steps 3 and 4, plus a new Navigator rule: "Hard stop: stop when a match is found."
- **Token budget awareness** (SKILL.md): New rule with concrete numbers — INDEX+hub ~50-70K tokens, full chain +400K+ tokens. Agents now understand the cost tradeoff.
- **Authoring exception** (SKILL.md): Mode 3 (Authoring) is the only mode that reads all sources exhaustively. Added explicit exception block so agents don't apply deep search to Navigator/Advisor.

### Changed
- **marketplaces/sources.md** trimmed from 175 lines / 8KB to ~70 lines / 2KB. Removed redundant marketplace listings (skillsmp, SkillsGate, ClawHub, Agent Bazaar, ClaudeMarketplaces), low-activity GitHub repos, and agent harness collections. Kept: skills.sh, agentskill.sh, 3 GitHub collections.
- **SKILL.md header stats**: Replaced skillsmp.com count with agentskill.sh (107k+).
- **README.md**: Added Installation section with clone + config steps. Fixed structure tree to show `~/.hermes/kb/` instead of `hermes-skill-hq/`. Updated ecosystem description.
- **README.md ecosystem count**: "11 external marketplaces" → "skills.sh ecosystem".
- **All guide SKILL.md files**: Replaced `~/projects/hermes-skill-hq/` with `~/.hermes/kb/` as canonical install path across 6 files.
- **kb-architecture/SKILL.md**: Fixed System Overview diagram showing wrong KB path. Removed duplicate directory structure trees.

### Why
- eval-3 (dev-setup-authoring) burned 1.39M tokens — the agent read INDEX → Featured → Hub → all marketplaces in sequence despite hub already having a partial match. Hard-stop rule closes that path.
- eval data showed with_skill averages 452K tokens vs 130K without. Most of that overhead was unnecessary source chaining on simple tasks.
- README lacked install instructions for new users. Structure tree showed `hermes-skill-hq/` instead of `~/.hermes/kb/`.

---

## [2026-05-06] — v4.1.2 Three Directives

Added explicit **3 directives** to SKILL.md "What HQ Is" section:
1. **Explore first** — consult HQ before improvising (INDEX → hub → marketplaces)
2. **Advise proactively** — recommend skills before the user asks
3. **Instruct all agents** — SKILL.md is orientation for any AI entering this ecosystem

Added **"Plan first"** principle: before executing a task with a known skill, load the skill first.

Updated frontmatter description to cover all 7 core directives from original design intent.

Added `guides/standards.md` — official Hermes skill schemas sourced from
`skill-creator/references/schemas.md`. Covers SKILL.md frontmatter schema,
8 JSON schemas for evals/grading/benchmarks, directory conventions, and tier reference.

### Changed
- SKILL.md Mode 3: Authoring now checks `guides/standards.md` before authoring

Based on first eval run with skill-creator (5 evals × 2 configurations).

### Why
- eval-1: Navigator didn't show INDEX lookup — agent jumped straight to proposing
- eval-3: depth guidance missing — compound tasks took 371s with verbose reports
- eval-5: Advisor template worked but "Checked INDEX" pattern wasn't explicit

### Changed
- **Navigator: show your work** (SKILL.md): Now requires naming what was checked.
  "Checked INDEX — found X. Want me to load it?" Lets user catch mistakes early.
- **Navigator: depth guidance** (SKILL.md): Simple tasks = 1-2 sentences.
  Compound tasks = structured report showing INDEX → Hub → Marketplace.
- **Authoring: gap logging** (SKILL.md): Explicitly name the gap before offering
  to create. "Python project scaffolding has no matching skill — that's a gap."
  Log unfulfilled gaps to INDEX.md → "Skill Gaps I Notice" table.
- **Advisor template aligned** (proactive-recommendations.md): Now uses
  "Checked INDEX — found [skill] for this" pattern, matching Navigator.

---

## [2026-05-06] — v4.0.0 Major Redesign

Complete rewrite under the new `hermes-skill-hq` name.

### Added
- **3-mode operating model** in root SKILL.md: Navigator, Advisor, Authoring
- **Proactive advisor system** in `advisory/`: triggers, templates, signal-detection framework
- **Marketplaces guide** in `marketplaces/`: external skill sources beyond the Hermes hub
- **Maintenance workflow** in `maintenance/`: update steps, changelog template
- **Skill Gaps I Notice** section in INDEX.md for logging discovered opportunities
- **Marketplaces callout** at top of INDEX (check before building from scratch)
- `hub-explorer` now references `marketplaces/sources.md` before upstream build
- **Marketplace research** (May 2026): surveyed 11 external skill marketplaces. sources.md updated with full findings: skills.sh (canonical, 91k+), agentskill.sh (107k+), skillsmp.com (1.24M+), ClawHub (64k+), ClaudeMarketplaces (curated directory), Agent Bazaar (paid x402), agentskills.io (SKILL.md specification), addyosmani/agent-skills (29k stars, production-grade).
- **Extended research** (May 2026): GitHub search + agent-skill.co. Added: heilcheng/awesome-agent-skills (4.6k stars, agent-skill.co companion), SkillsGate (visual manager, 380 stars), OpenCode-specific collections (DamingDong/opencode-skills-hub, Leo-Lyne/ai-config-hub), agent harness repos (affaan-m/everything-claude-code 174k stars, omo/oh-my-openagent 56k stars), OpenCode ecosystem gap note (underserved — no dedicated marketplace as of May 2026).

### Changed
- Root SKILL.md completely rewritten as the AI agent instruction set
- INDEX.md scrubbed: removed stale entries, garbled text, wrong skill names, KB→HQ references
- Root DESCRIPTIONS.md updated with new structure
- Guides DESCRIPTIONS.md expanded

### Removed
- All mdlint references (skill lives in hub now)
- mdlint-study case study (KB→hub reference removed)
- general/mdlint/ directory (replaced by hub's markdown-formatter)
- guides/mdlint-study/ directory
- Redundant proposal template (now in SKILL.md)
- Redundant hub search code (hub-explorer is authoritative)

---

*Older entries go below*
