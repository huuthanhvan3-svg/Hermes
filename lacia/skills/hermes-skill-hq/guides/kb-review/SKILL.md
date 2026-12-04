---
name: kb-review
description: >
  Health check and improvement routine for the skills knowledge base at
  ~/.hermes/kb/. Run periodically to: check for stale entries,
  verify skill descriptions match reality, review the task→skill matrix
  for gaps, and surface new patterns worth documenting.
compatibility: hermes
metadata:
  version: "1.0.0"
  author: CodeSigils
  purpose: knowledge-base-maintenance
  tags: [knowledge-base, maintenance, review]
---

# KB Review — Skills Knowledge Base Health Check

Use this skill periodically (e.g. weekly or after significant work sessions) to
keep the KB current and useful.

## What to Check

### 1. Skill Descriptors Still Accurate?

For each skill in `index/INDEX.md`, verify:

- The `Best Skill` still exists and works
- The `Why` description is still true
- Any `Alternatives` are still valid

Run: read the relevant SKILL.md files and verify.

### 2. Task Matrix — Any Gaps?

Review the task categories in `index/INDEX.md`. Ask:

- Are there task types you encountered recently that aren't listed?
- Any skill recommendations that turned out to be wrong?
- Any skills that should be split or merged?

### 3. Recent Skills Worth Adding?

Use hub exploration to find new skills worth adding:

- Run hub exploration script (see below) with recent task keywords
- Check `hermes skills browse` for popular new entries
- Load promising skills with `skill_view(name)` and evaluate

### 4. KB Usage Patterns

Check `~/.hermes/skills/.usage.json` to see which KB skills are most used.
Update the INDEX with frequently needed categories.

### 5. Case Study — Any Updates?


Update the checklist when items are completed.

## Hub Exploration Script

Use this to find relevant skills from the Hermes hub catalog:

```python
import json
from pathlib import Path

index_path = Path.home() / ".hermes/skills/.hub/index-cache/hermes-index.json"
data = json.load(open(index_path))
skills = data if isinstance(data, list) else data.get("skills", data.get("data", []))

# Filter by keyword in name or description
keyword = "docker"  # change this
matches = [
    s for s in skills
    if keyword.lower() in s.get("name", "").lower()
    or keyword.lower() in s.get("description", "").lower()
]
# Sort: official first, then by name
matches.sort(key=lambda s: (s.get("source") != "official", s.get("name", "")))
for s in matches[:10]:
    print(f"[{s.get('source','?'):20}] {s.get('name')}: {s.get('description','')[:60]}")
```

## Update Checklist

| Item | File to edit | Done? |
| :--- | :----------- | :---- |
| Stale skill descriptions | `index/INDEX.md` | [ ] |
| New task categories | `index/INDEX.md` | [ ] |
| 
| New patterns documented | New skill file | [ ] |

## After Review

After making updates:

1. Run `/reset` to refresh the skills index
2. Verify new skills appear: `hermes skills list`
3. Test any changed commands
