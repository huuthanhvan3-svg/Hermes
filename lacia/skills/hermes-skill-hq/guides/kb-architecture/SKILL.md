---
name: kb-architecture
description: >
  Reference for the Skills Knowledge Base system architecture at
  ~/.hermes/kb/. How the KB is structured, how skills are discovered,
  how the hub integrates, and how to extend the system. For AI agents and humans.
compatibility: hermes
metadata:
  version: "2.0.1"
  author: CodeSigils
  purpose: documentation
  tags: [knowledge-base, architecture, system-design]
  kb_principle: >
    The KB is REFERENCE ONLY. It is not a working workspace. Hermes reads it
    to learn conventions, discover patterns, and plan skill authoring.
    The actual work is done by installed hub skills in ~/.hermes/skills/.
---

# KB Architecture Reference

**Location:** `~/.hermes/kb/`
**Auto-discovered by Hermes** via `external_dirs` in `~/.hermes/config.yaml`

---

## Two-Layer System

The KB and hub skills serve **different purposes** — do not conflate them.

| Layer | Location | Role | Used how |
| :--- | :--- | :--- | :--- |
| **KB reference** | `~/.hermes/kb/` | Curated best practices, guides, patterns. REFERENCE ONLY — not a working workspace. | `skill_view` when learning conventions, planning, or authoring |
| **Hub installed skills** | `~/.hermes/skills/` | Working tools installed locally. These are what the agent actually executes. | `skill_view` when executing a task |

**The KB is not a working directory.** Do not cd into it, write files there
during a task, or treat it as a sandbox. It is a curated library. The hub
skills are the tools; the KB is the manual for using them well.

**Rule:** If the KB has guidance on a task area and hub has a skill in that area,
consult KB first for best practices, then load the hub skill to execute. The KB
encodes *how*; hub skills do *what*.

## System Overview

```
┌─────────────────────────────────────────────────────────┐
│  User (Hermes CLI / Gateway / IDE)                      │
└──────────────────────────┬──────────────────────────────┘
                           │
           ┌───────────────┴────────────────┐
           │  Hermes Agent                  │
           │  ├── Reads KB for conventions  │  ← KB is REFERENCE
           │  ├── Loads hub skills to work  │  ← hub skills DO work
           │  ├── Checks index/INDEX.md      │
           │  └── Follows skill workflows   │
           └───────────────────────────────┘
                           │
     ┌─────────────────────┼─────────────────────┐
     │                     │                     │
┌────▼──────┐   ┌──────────▼──────────┐   ┌─────▼─────────┐
│ Hub (~2K) │   │ KB (local)         │   │ Hermes skills │
│ hermes-  │   │ ~/.hermes/kb/       │   │ ~/.hermes/   │
│ agent hub │   │ (hermes-skill-hq)  │   │ skills/       │
│ (~93 inst)│   │ REFERENCE ONLY     │   │ INSTALLED     │
└───────────┘   └────────────────────┘   └───────────────┘
```

---

## KB Layers

| Layer | Location | Purpose | Loaded how |
| :---- | :------- | :------ | :--------- |
| **hermes-skill-hq** | `~/.hermes/kb/SKILL.md` | AI instruction set: 3-mode operating model | `skill_view(name="hermes-skill-hq")` — load first |
| **KB INDEX** | `index/INDEX.md` | Curated task→skill matrix | Via hermes-skill-hq Navigator mode |
| **KB Guides** | `guides/` | Deep-dive best practices and patterns | `skill_view` when authoring or maintaining |
| **KB Advisory** | `advisory/` | Proactive recommendation triggers | Via hermes-skill-hq Advisor mode |
| **KB Marketplaces** | `marketplaces/` | External skill sources | Via hermes-skill-hq Authoring mode |
| **Hub Installed** | `~/.hermes/skills/<cat>/` | 93+ working tools | `skill_view` when executing tasks |

---

## Skill Discovery Flow

```
New task arrives
  │
  ├─► Check index/INDEX.md (local curated matrix)
  │     ├─ Match found → propose → load skill → execute
  │     └─ No match → continue
  │
  ├─► Search hub catalog (local JSON cache)
  │     ├─ Keyword search → evaluate → propose → load → execute
  │     └─ No match → offer to create new skill
  │
  └─► After task: offer to save pattern as new skill
```

---

## Skill Directory Structure

```
~/.hermes/kb/              ← hermes-skill-hq (KB reference — skill named "hermes-skill-hq")
├── SKILL.md              ← skill entry point + AI instruction set (3-mode model)
├── DESCRIPTIONS.md
├── index/
│   ├── INDEX.md          ← Task→skill matrix
│   └── DESCRIPTIONS.md
├── guides/               ← Deep-dive guides (each is its own skill)
│   ├── hub-explorer/
│   ├── skill-authoring-best-practices/
│   ├── agent-best-practices/
│   ├── kb-architecture/
│   ├── kb-review/
│   └── skill-creator-guide/
├── advisory/             ← Proactive recommendation system
│   ├── proactive-recommendations.md
│   └── signal-detection.md
├── marketplaces/         ← External skill sources
│   └── sources.md
├── maintenance/          ← Update workflow + changelog
│   ├── changelog.md
│   ├── changelog-template.md
│   └── update-workflow.md
└── references/           ← Session-specific detail
    └── kb-eval-patterns.md
```

---

## How Hermes Discovers Skills

Skills in `external_dirs` are scanned at startup. Each subdirectory containing
a `SKILL.md` becomes a skill. The skill's `name` field in frontmatter is the lookup key.

```
~/.hermes/kb/guides/hub-explorer/SKILL.md
  → name: hub-explorer
  → skill_view(name="hub-explorer") finds it

~/.hermes/skills/autonomous-ai-agents/hermes-agent/
  → name: hermes-agent
  → skill_view(name="hermes-agent") finds it
```

**External dirs vs built-in:**

- `~/.hermes/skills/` — Hermes's own skill registry (hub + bundled)
- `external_dirs` in config — additional directories to scan

**Two skill systems:**

- Hermes skills: `~/.hermes/skills/<category>/<name>/SKILL.md`
- OpenCode skills: `~/.config/opencode/skills/<name>/SKILL.md`

---

## Frontmatter Specification

Hermes SKILL.md frontmatter uses YAML. Only these fields are recognized:

```yaml
---
name: skill-name                    # REQUIRED — lookup key, lowercase, hyphens
description: >                     # REQUIRED — brief description
  One-line summary.
compatibility: hermes              # Optional — hermes, opencode, or both
metadata:                          # Optional — arbitrary key-value
  version: "1.0.0"
  author: CodeSigils
  tags: [tag1, tag2]
---
```

Everything outside `metadata:` is ignored by the skill system.
Put version, author, tags inside `metadata:`.

---

## KB Maintenance

| When | Action |
| :--- | :------ |
| New task category appears | Update `index/INDEX.md` |
| Workflow repeated 3+ times | Save as skill in appropriate category |
| Mistake made | Add to `skill-authoring-best-practices` |
| Hub search succeeds | Propose to user, consider adding to INDEX |
| Discovered skill gap | Log in INDEX.md → "Skill Gaps I Notice" table |
| New external source found | Update `marketplaces/sources.md` |
| Monthly maintenance | Run `kb-review`, refresh marketplaces, update changelog |
| KB edited | Run `/reset` to refresh |

---

## Adding a New Skill to the KB

**Step 1 — Plan first.** Discuss the approach with the user before creating files,
especially before irreversible actions like `git init`.

**Step 2 — Name it at the class level.**
The name must make sense as a recurring skill, not a one-time task.

**Step 3 — Pick the right category:**
- `guides/` — KB reference guides (hub-explorer, best-practices, architecture)
- `advisory/` — proactive recommendation system content
- `marketplaces/` — external skill source documentation
- `maintenance/` — update workflow and changelog
- `references/` — condensed session-specific knowledge

**Step 4 — Write the SKILL.md:**
```yaml
---
name: my-new-skill
description: >
  Brief one-liner. Trigger keywords here so skill_view matches naturally.
compatibility: hermes
metadata:
  version: "1.0.0"
  author: CodeSigils
  tags: [task, type]
---
# My New Skill

## Tool
How to find/run it

## Commands
Exact commands with flags that work

## Pitfalls
Known issues + workarounds

## References
| File | What's in it |
| :--- | :---------- |
| `references/<subtopic>.md` | Session-specific detail |

## Verification
How to confirm it works
```

**Step 5 — Add to `index/INDEX.md`** under the relevant domain.

**Step 6 — Log in `maintenance/changelog.md`.**

**Step 7 — Run `/reset`.**

---

## Integration with AGENTS.md

The `~/.hermes/AGENTS.md` file contains persistent directives that apply to all
sessions. The hermes-skill-hq integration directive should live there:

```markdown
## hermes-skill-hq (Persistent Directive)

Load `hermes-skill-hq` at the start of every session. It provides:
1. Navigator: Check index/INDEX.md for task→skill matching
2. Advisor: Proactively recommend skills based on user context
3. Authoring: Pair with skill-creator when building new skills

Before irreversible actions (git init, deleting skills, publishing):
  → Discuss the plan with the user first
```

### Skill Quality Bar

| Aspect | Standard |
| :------ | :------- |
| **Naming** | Class-level (tool-name), not task-specific |
| **SKILL.md** | Rich body: frontmatter + how + pitfalls + verification |
| **references/** | Session-specific detail, not a full docs mirror |
| **Triggers** | Keywords in description that match natural language |
| **Verification** | At least one command verified to work |

---

## hermes-skill-hq vs Hub

| Aspect | hermes-skill-hq (KB reference) | Hermes Hub (installed skills) |
| :----- | :----------------------------- | :--------------------------- |
| Location | `~/.hermes/kb/` | `~/.hermes/skills/` |
| Role | Best practices, guides, patterns, advisor | Working tools — what the agent executes |
| What agent does | Reads to learn conventions, proposes skills | Loads and follows to execute tasks |
| Scope | User-specific, curated, 110 skills | Generic community, 2043 indexed, 93 installed |
| Maintenance | Manual, curated, `changelog.md` | `hermes skills install/remove` |
| Shape | Class-level umbrellas + references/ | Individual SKILL.md per tool |

**Strategy:** Use hermes-skill-hq (load `hermes-skill-hq` first) to understand conventions,
browse the task→skill INDEX, and get proactive recommendations. Use hub skills to
execute the actual work.
