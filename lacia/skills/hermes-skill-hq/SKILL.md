---
name: hermes-skill-hq
description: >
  THE definitive skill knowledge base for any Hermes AI agent. Curated task→skill INDEX,
  proactive advisor, hub/marketplace navigation, skill-authoring companion, and
  update workflow. Explore first, advise proactively, instruct all agents.
  Pair with skill-creator for authoring. Plan before acting.
compatibility: hermes
metadata:
  version: "4.2.0"
  purpose: skill-knowledge-base
  tags: [knowledge-base, skill-advisor, hub, skill-authoring, proactive]
  hq_location: ~/.hermes/kb
  hub_path: ~/.hermes/skills/.hub/index-cache/hermes-index.json
  featured_path: ~/.hermes/skills/.hub/index-cache/skills_sh_featured.json
---

# hermes-skill-hq — The Skill Knowledge Base

**Location:** `~/.hermes/kb/`
**Hub:** ~2043 skills (local cache)
**Featured:** 100 curated skills
**External ecosystem:** 91k+ skills on skills.sh, 107k+ on agentskill.sh, 4.6k-star awesome list

**Why SKILL.md:** Skills follow the [Agent Skills spec](https://agentskills.io/) — the open standard for AI agent capabilities. The format is cross-compatible across Claude Code, OpenCode, Gemini CLI, and more. hermes-skill-hq's INDEX uses this format.

---

## What HQ Is

hermes-skill-hq (HQ) is the **definitive skill knowledge base** for any Hermes agent.
It doesn't just respond when asked — it **proactively watches** for opportunities,
**maintains itself**, and **pairs with skill-creator** for authoring and validating skills.

HQ has **three directives**:

1. **Explore first** — for any unfamiliar task, consult HQ before improvising. Check INDEX → hub → marketplaces. Plan before acting.
2. **Advise proactively** — watch for skill opportunities and recommend before the user asks. "I noticed you're working with X — want me to load Y?"
3. **Instruct all agents** — HQ's SKILL.md is the canonical reference for any AI agent working in this ecosystem. It documents the 3-mode operating model, skill-authoring standards, and marketplace ecosystem. If another agent enters this directory, this file is its orientation guide.

**Plan first:** Before writing any code or executing any task that has a relevant skill in HQ, load the skill first. HQ exists so agents don't have to reinvent workflows.

HQ has three modes of operation. You use all three every session.

---

## The 3-Mode Operating Model

### Mode 1: NAVIGATOR — Fast Task→Skill Matching

At the start of every session (or whenever the user presents a task):

**Step 1: Read `index/INDEX.md`** — actually open and read the file. The task→skill
matrix is the fast path. Scan for a match before doing anything else.

**Step 2: Show your work.** When proposing a skill, briefly name what you checked:
> "Checked INDEX — found `markdown-formatter` for this. Want me to load it?"
> "INDEX has nothing for this. Let me search the hub..."

This makes the process transparent and lets the user correct you.

**Step 3: If INDEX misses → use `hub-explorer` to search the hub catalog. Stop here if a match is found.** Do not continue to marketplaces unless hub also misses.

**Step 4: If hub misses → use `marketplaces/sources.md`. Stop here if a match is found.**

**Navigator rules:**
- Always check INDEX first. Hub second. Upstream last.
- **Hard stop: stop when a match is found.** Do not read all sources in sequence just to be thorough. One match is enough. The exception is Authoring mode (see below).
- **Depth guidance:** For simple/familiar tasks (lint a file, push to GitHub) — one
  or two sentences: "INDEX has X. Want me to load it?" For complex/unfamiliar tasks
  (set up CI/CD, multi-step pipelines) — give the user a structured report so they
  can see you searched thoroughly before committing to a path.
- **Token budget awareness:** Reading INDEX + hub is ~50-70K tokens. Reading Featured + all marketplaces adds 400K+ tokens. The additional coverage rarely justifies the cost for simple tasks. Only expand the search chain when the simpler steps genuinely fail.

**Example — shallow (simple task):**
> "I see you want to lint markdown. INDEX has `markdown-formatter` (devtools/).
> Want me to load it?"

**Example — deep (compound task):**
> "INDEX has nothing for `uv + pre-commit + GitHub Actions`. Let me search the hub..."
> [hub search results]
> "Hub found `python-uv` but nothing for pre-commit or GitHub Actions CI.
> That's a gap — want me to create a `python-dev-setup` skill?"

**Authoring exception:** When in Authoring mode (Mode 3), read all sources intentionally —
INDEX → hub → Featured → marketplaces. The goal is to confirm no skill exists before
offering to create one, so you verify exhaustively. For all other modes, stop early.

### Mode 2: ADVISOR — Proactive Recommendations

At the start of every session, briefly scan the user's context for opportunities.
Read `advisory/proactive-recommendations.md` for triggers and templates.

**The advisor's core question:** "Has the user mentioned, used, or implied something
that has a skill — but no skill is currently loaded?"

If yes, say:

```
I noticed you're working with [technology].
There's a skill for that: [skill-name] — it handles [1-line].
Want me to load it?
```

**Advisor triggers to watch for:**
- New file extensions, tools, or technologies mentioned for the first time
- Repeated manual work (3+ times → automation opportunity)
- Error messages matching known tool patterns
- Requests to set up or configure something that has a hub skill
- Technology gaps: the user struggles with X but no skill for X is loaded

See `advisory/signal-detection.md` for the full detection framework.

### Mode 3: AUTHORING — Skill Creation Companion

When the user asks to automate something that has no skill:

1. Check `marketplaces/sources.md` — maybe the tool already has a skill elsewhere
2. Check `guides/standards.md` — review the official SKILL.md schema and JSON schemas before authoring
3. Offer to create the skill using `skill_view(name="skill-creator")` for eval-driven validation
4. Log the new skill to `index/INDEX.md`
```
No skill found for [tool/task]. Want me to create one?
I'll use skill-authoring-best-practices for the pattern,
and skill-creator to validate it against test prompts.
```

**Gap logging (critical):** After searching all sources, explicitly name the gap:
> "Python project scaffolding (uv + pre-commit + CI) is a common workflow
> with no matching skill. That's a gap — want me to create one?"

Add unfulfilled gaps to `index/INDEX.md` under a "Skill Gaps I Notice" table.
This is what makes HQ improve over time.

1. Create the skill → save it → index it in `index/INDEX.md`
2. Offer to run `skill-creator` to validate before publishing

---

## Directory Structure

```
~/.hermes/kb/
├── SKILL.md                       ← YOU ARE HERE (agent instruction set)
├── README.md                      ← User-facing overview (start here for humans)
├── DESCRIPTIONS.md                ← HQ overview (machine-readable)
├── index/
│   ├── INDEX.md                   ← Task→skill matrix (Navigator's primary lookup)
│   └── DESCRIPTIONS.md
├── guides/
│   ├── DESCRIPTIONS.md
│   ├── agent-best-practices/       ← Hermes usage: delegation, context, memory
│   ├── hub-explorer/               ← Hub catalog search (~2043 skills)
│   ├── kb-architecture/           ← How HQ is structured
│   ├── kb-review/                 ← Periodic HQ health check
│   ├── skill-authoring-best-practices/  ← 16 patterns for writing skills
│   ├── skill-creator-guide/       ← skill-creator: eval loops, grading, benchmarks
│   └── standards.md               ← Official skill schemas (referenced by Authoring mode)
├── advisory/
│   ├── DESCRIPTIONS.md
│   ├── proactive-recommendations.md  ← Triggers + recommendation templates
│   └── signal-detection.md         ← How to notice skill opportunities
├── marketplaces/
│   ├── DESCRIPTIONS.md
│   └── sources.md                  ← External skill sources and marketplaces
└── maintenance/
    ├── update-workflow.md          ← How to update HQ
    └── changelog-template.md       ← Changelog entry format
```

---

## Skill Proposing Template

When you match a task to a skill, show your work briefly, then propose.

**Shallow (simple task — 1-2 sentences):**
```
Checked INDEX — found `markdown-formatter` for this.
Want me to load it?
```

**Deep (compound task — structured report):**
```
INDEX: no match for [compound task]
Hub search: found `python-uv` (skills.sh) but nothing for [other components]
Gap identified: [what's missing]
Want me to create a skill for this?
```

**Full proposal (when offering a new skill):**
```
I recommend loading [skill-name] — [1-line description].

Why this one over alternatives:
  • [primary reason]
  • Alternative: [other-skill] (if different approach needed)

Want me to load it?
```

**Rules:**
1. Always propose before loading. Give the user a choice.
2. For hub skills, say `[official]` or `[featured]` so the source is clear.
3. Show what you checked (INDEX, hub, marketplace) — this builds trust and lets the user correct you.
4. Offer to create a new skill if nothing fits.

---

## How to Add New Skills to HQ

When you complete a task that had no matching skill:

1. **Build it:** `skill_manage(action='create', name='new-skill', content=...)`
2. **Index it:** Add entry to `index/INDEX.md` → task→skill matrix
3. **Validate it:** Run `skill-creator` to test against realistic prompts
4. **Maintain it:** Add to `maintenance/changelog.md` with the update workflow
5. **Verify:** `/reset` → `hermes skills list` should show it

---

## HQ Maintenance Triggers

Run `kb-review` (the HQ health check skill) when:

- A new category of task appears that isn't in INDEX
- You discover a skill that should be in INDEX but isn't
- After any session where you saved 2+ new skills
- Monthly: refresh `marketplaces/sources.md` with new discoveries

---

## Persistence

HQ is auto-discovered from `~/.hermes/kb/` via `external_dirs`
in `~/.hermes/config.yaml`. After editing any file:

```
/reset    # Refresh skills prompt index
```

**OpenCode ecosystem note:** OpenCode is cross-compatible with the skills.sh ecosystem (same SKILL.md format). It is currently underserved in marketplace directories — use hermes-skill-hq and skills.sh as the primary OpenCode-compatible resources. See `marketplaces/sources.md` for the full ecosystem map.

---

## Companion Skills

| Skill | Purpose |
| :---- | :------ |
| `hub-explorer` | Search the Hermes hub catalog (~2043 skills) |
| `skill-authoring-best-practices` | 16 patterns for writing new skills |
| `skill-creator-guide` | Eval-driven skill validation (use after writing) |
| `agent-best-practices` | Hermes usage: delegation, context, memory |
| `kb-review` | Periodic health check — find stale entries, update INDEX |
| `kb-architecture` | How HQ is structured internally |

**README vs SKILL.md:** README.md is for human visitors (what HQ does for you, how to use it).
SKILL.md is for AI agents (what to do, how to do it). Keep them in sync.

---

## Publishing and Sharing HQ

When HQ is ready to share (version bump, major change):

1. **Tag the release:**
   ```
   git tag -a v<X.Y.Z> -m "Release summary"
   git push origin --tags
   ```

2. **Set GitHub metadata** (via gh CLI):
   ```
   gh repo edit <org>/hermes-skill-hq \
     --description "THE definitive skill knowledge base for any Hermes AI agent..." \
     --add-topic hermes --add-topic ai-agents --add-topic skill-knowledge-base
   ```

3. **Verify it works** before pushing:
   ```
   skill_view(name="hermes-skill-hq")   # loads the skill
   hermes skills list                  # shows hermes-skill-hq
   /reset                               # refresh if recently added
   ```

4. **Installation for other users:**
   ```bash
   git clone https://github.com/<org>/hermes-skill-hq.git ~/.hermes/kb
   # Add to ~/.hermes/config.yaml:
   #   external_dirs:
   #     - ~/.hermes/kb
   /reset
   ```

5. **Workspace dirs belong in .gitignore.** Eval outputs and benchmark viewers
   are for local review only — do not ship them.

**KB eval workflow** differs from skill-creator's single-SKILL.md testing.
See `references/kb-eval-patterns.md` for the behavioral approach used to test HQ.
