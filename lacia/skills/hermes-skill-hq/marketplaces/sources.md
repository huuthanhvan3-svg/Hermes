# Skill Marketplaces & External Sources

The last stop before building a skill from scratch. Check these sources when
the hub and INDEX have no match.

---

## Search Order

1. **Hermes hub** (local cache) — ~2043 skills, always check first
2. **skills.sh** — 91k+ skills, canonical skill directory
3. **Featured skills** (local) — 100 curated from major sources
4. **GitHub** — specific high-quality collections below
5. **Build from scratch** — if the tool exists but no skill does

---

## Canonical Marketplace

| Name | URL | Skills | Notes |
|------|-----|--------|-------|
| **skills.sh** | https://skills.sh/ | 91k+ | Primary source. Browse by agent, search, install CLI. |

## Backup Search

| Name | URL | Skills | Notes |
|------|-----|--------|-------|
| **agentskill.sh** | https://agentskill.sh/ | 107k+ | Indexes skills.sh + GitHub. Browse by role, platform, agent. |

## High-Quality GitHub Collections

| Repo | Stars | Notes |
|------|-------|-------|
| `addyosmani/agent-skills` | 29k | Production-grade engineering skills. Very active. Has `.opencode/skills` symlink. |
| `anthropics/skills` | — | Gold standard. skill-creator lives here. |
| `heilcheng/awesome-agent-skills` | 4.6k | Curated awesome list. Companion site: https://agent-skill.co |

## Featured Skills (Local)

Located at `~/.hermes/skills/.hub/index-cache/skills_sh_featured.json`.
100 curated skills from the Hermes hub. Check this before going upstream.

---

## When Nothing Works

If all sources are exhausted:

1. Document: add "no skill found: [task]" to INDEX under the relevant category
2. Offer: "I couldn't find a skill for [task]. Want me to build one?"
3. If yes: use `skill-authoring-best-practices` + `skill-creator` to build and validate
4. If no: log the gap for future `kb-review`

---

## How to Add New Sources

1. Verify the source is real, active, and has installable skills
2. Add name, URL, skills count, and notes to this file
3. Log the addition in `maintenance/changelog.md`
4. Test: can you search it? Can skills be installed?

*Last updated: check `maintenance/changelog.md`*
