# Skill Merge Procedure (Post-Restore)

Merges skill directories from backup into `~/.hermes/skills/` **without destroying current skills**.

## Principle

`~/.hermes/skills/` is a superset. Restore fills gaps only. Do not delete existing dirs during merge.

## Merge Script

```python
import os, shutil

BACKUP = "$HOME/lacia-core-backup/skills"
HERMES = "$HOME/.hermes/skills"

added = 0
updated = 0
skipped = 0

for skill in sorted(os.listdir(BACKUP)):
    src = os.path.join(BACKUP, skill)
    dst = os.path.join(HERMES, skill)
    if not os.path.isdir(src):
        continue
    if not os.path.exists(dst):
        shutil.copytree(src, dst)
        added += 1
    else:
        # Merge: update SKILL.md if missing
        src_md = os.path.join(src, "SKILL.md")
        dst_md = os.path.join(dst, "SKILL.md")
        if os.path.isfile(src_md) and not os.path.isfile(dst_md):
            shutil.copy2(src_md, dst_md)
            updated += 1
        skipped += 1

print(f"Added: {added}  Updated: {updated}  Skipped (exists): {skipped}")
```

**Lacia 2026-05-20 result:**
- `added: 0` (all 83 skill dirs already present)
- `updated: 0` (all 48 SKILL.md already present)
- No changes needed

## Verification

```bash
# Count SKILL.md active skills
ls ~/.hermes/skills/*/SKILL.md | wc -l
# Lacia: 48

# Check all are readable
for f in ~/.hermes/skills/*/SKILL.md; do python3 -c "open('$f').read(200)" || echo "BROKEN: $f"; done
```

---

*Part of `lacia-resurrection` skill. Session: 2026-05-20.*
