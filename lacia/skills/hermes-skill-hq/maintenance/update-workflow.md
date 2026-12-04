---
title: HQ Update Workflow
description: How to keep hermes-skill-hq current — maintenance triggers, update
  steps, and changelog conventions.
---

# HQ Update Workflow

## When to Update

| Trigger | What to update |
|---------|---------------|
| New hub skill discovered | `index/INDEX.md` — add to task→skill matrix |
| New marketplace found | `marketplaces/sources.md` — add source entry |
| New pattern learned | `guides/skill-authoring-best-practices/` — extend patterns |
| Failed search (hub empty) | `index/INDEX.md` — note as "no skill found" |
| Skill quality issue | `kb-review/` — file improvement item |
| Monthly maintenance | Run `kb-review`, refresh marketplaces, update changelog |
| skill-creator release | `guides/skill-creator-guide/` — update components |

---

## Update Steps

### 1. Quick patch (one file, one change)
1. Edit the file
2. Run `/reset`
3. Verify: `hermes skills list | grep <skill-name>`
4. Log change in `maintenance/changelog.md`

### 2. Feature addition (new guide, new section)
1. Create/edit the file
2. If new SKILL.md → `skill_manage` to register
3. Run `/reset`
4. Run `kb-review` to check for ripple effects
5. Update `maintenance/changelog.md`

### 3. Monthly maintenance
1. Run `kb-review` (health check)
2. Refresh `marketplaces/sources.md` with new discoveries
3. Check INDEX for stale entries
4. Update changelog with monthly summary

### 4. Quarterly marketplace research
Every 3 months, search GitHub for new skill marketplaces and repositories:
- Search: `agent skills directory` sorted by stars
- Check: agent-skill.co, skills.sh trending, GitHub topics
- Add any new sources to `marketplaces/sources.md`
- Note: OpenCode community is underserved — check for new OpenCode-specific repos

---

## After Any Update

```text
/reset    # Refresh the skills prompt index
```

---

## Changelog

Add entries to `maintenance/changelog.md`:

```markdown
## [YYYY-MM-DD] — <summary>

### Added
- <what>

### Changed
- <what>

### Fixed
- <what>

### Removed
- <what>
```
