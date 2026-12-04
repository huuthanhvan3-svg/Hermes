# Backup Verification Checklist

Use before any restore to avoid restoring corrupted or stale data.

## Structure Check

Run these in `$BACKUP_DIR`:

```bash
# Top-level files that must exist
for f in state.db config.yaml skill_registry.json summary.json; do
  [ -f "$f" ] || echo "MISSING: $f"
done

# Skills directory
ls skills/ | wc -l
# Expected: 83 dirs

# SKILL.md count
ls skills/*/SKILL.md 2>/dev/null | wc -l
# Expected: 48
```

## Snapshot List

```bash
ls snapshots/
# hermes_backup_YYYYMMDD_HHMM_full
# hermes_backup_YYYYMMDD_HHMM_light
```

Select the **latest `_full`** snapshot. If none exist, the latest `_light` still contains `state.db`.

## state.db Sanity

```bash
# Human-readable size
du -h state.db snapshots/*/state.db

# SQLite integrity
python3 -c "import sqlite3; sqlite3.connect('state.db').execute('PRAGMA integrity_check')"
# Must return: ok
```

**Minimum good state.db:** 1 MB (active DB with sessions)
**Healthy range:** 30–50 MB

## References Check

```bash
ls references/
# Should contain: aitmpl-full-catalog.json, ecc-skills-index.json, pg-slot-tools-catalog.json
```

## What a "Good" Backup Looks Like

| File/Signal | Green | Yellow | Red |
|---|---|---|---|
| state.db size | 30–50 MB | 1–29 MB | 0 B or missing |
| snapshots/ | ≥ 3 entries | 1–2 entries | empty |
| skills/*/SKILL.md | ≥ 48 | 1–47 | 0 |
| Cron present | cron/crontab_backup.txt | scripts/ only | neither |
| Scripts | hermes_backup.sh + manager.py | one or the other | none |

---

*Part of `lacia-resurrection` skill. Session: 2026-05-20.*
