# Cron + Backup Scripts Reinstall

Hermes runs three automated backup jobs via cron. After a fresh restore, reinstall them.

## Backup Scripts

Located in `$BACKUP_DIR/scripts/`:

| Script | Frequency | Purpose |
|---|---|---|
| `hermes_backup.sh` | Daily 2 AM | Git commit + push entire backup repo |
| `hermes_backup_manager.py` | Every 30 min (light) + 2 hours (full) | Managed backup with rotation |

Install:
```bash
cp "$BACKUP_DIR/scripts/"*.sh "$BACKUP_DIR/scripts/"*.py "$HOME/"
chmod +x "$HOME/hermes_backup.sh" "$HOME/hermes_backup_manager.py"
```

## Crontab Installation

### Step 1 — Patch Paths

Backup crontab may have hardcoded old home path (e.g., `/home/laciasupperai/`).
Replace before installing:

```bash
OLD_HOME="laciasupperai"
NEW_HOME=$(whoami)
sed "s|/home/$OLD_HOME/|/home/$NEW_HOME/|g" "$BACKUP_DIR/cron/crontab_backup.txt" > /tmp/crontab.patched
```

### Step 2 — Install

```bash
crontab /tmp/crontab.patched
```

### Step 3 — Verify

```bash
crontab -l
# Expected entries:
# */30 * * * * ... light backup
# 0 */2 * * * ... full backup
# 0 2 * * * ... daily push
# @reboot ... hermes-web-ui auto-start
```

## Log Locations

| Log | Written by |
|---|---|
| `~/backup.log` | `hermes_backup.sh` (daily push) |
| `~/backup_light.log` | `hermes_backup_manager.py light` |
| `~/backup_full.log` | `hermes_backup_manager.py full` |

## Manual Run (Test)

```bash
# Dry run list
python3 ~/hermes_backup_manager.py list

# Force light now
python3 ~/hermes_backup_manager.py light

# Force full now
python3 ~/hermes_backup_manager.py full
```

---

*Part of `lacia-resurrection` skill. Session: 2026-05-20.*
