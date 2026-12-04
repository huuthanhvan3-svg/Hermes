---
name: lacia-resurrection
description: >
  Restore Hermes Agent from backup after system failure or machine rebuild.
  User: Huu Thanh Van (lacia) — Vietnamese crypto trader + pentest.
  Use when state.db is missing/corrupted, skills need reinstall,
  or the entire ~/.hermes/ directory needs reconstruction from a GitHub backup repo.
  Covers: backup verification → state.db restore → skill merge →
  memory seeding (user + system rules) → cron reinstall → config sanity check → rebirth report.
origin: class-learned
version: 1.0.0
author: Hermes Agent (session 2026-05-20)
references:
  - references/backup-verification.md
  - references/state-restore.md
  - references/skill-merge.md
  - references/memory-seeding.md
  - references/cron-reinstall.md
  - references/rebirth-report.md
---

# LACIA Resurrection — Hermes Restore Procedure

Restores a Hermes Agent instance from a backup repository (private GitHub or local archive).
Designed for fast recovery after machine failure, disk wipe, or fresh OS install.

---

## When to Use

- `state.db` is missing, corrupted, or zero bytes
- `~/.hermes/skills/` is empty or partially filled
- Memory / sessions lost after reboot
- Moving Hermes to a new machine
- "Restore from backup" user request

---

## Prerequisites

1. **Backup repo URL** (private GitHub or local path)
   - Stored credential or token (GitHub PAT) or SSH key
   - Known path on current machine in `lacia-core-backup` or equivalent
2. **Root access** to `~/.hermes/` (current user must own it)
3. **Git** installed (for clone or pull)
4. **Zip/unzip** available (optional, for archive extraction)

---

## Procedure Overview

```
[1] BACKUP current state (before touching anything)
[2] VERIFY backup integrity
[3] RESTORE state.db
[4] MERGE skills
[5] SEED memory (user profile + critical rules)
[6] REINSTALL cron + backup scripts
[7] WRITE rebirth report
[8] VERIFY + next steps
```

---

## Step 1 — Backup Current State

**Always do this first.** Never restore over a running system without a copy.

```bash
# Copy state.db if present
cp ~/.hermes/state.db ~/.hermes/state.db.pre-resurrection

# Dump current state.db MD5 for comparison later
python3 -c "import hashlib; print(hashlib.md5(open('$HOME/.hermes/state.db','rb').read()).hexdigest()[:12])"
```

If `state.db` is empty or missing, skip this step — there is nothing to lose.

---

## Step 2 — Verify Backup Integrity

```bash
# Clone or update backup repo
BACKUP_DIR="$HOME/lacia-core-backup"
git clone <repo-url> "$BACKUP_DIR"   # first time
# or
cd "$BACKUP_DIR" && git pull          # subsequent

# Check snapshot list
ls "$BACKUP_DIR/snapshots/"
# Hermes backup pattern: hermes_backup_TIMESTAMP[_full|_light]

# Check backup structure
ls "$BACKUP_DIR" | grep -E '^(skills|state.db|config.yaml|references|scripts|cron)$'
# Expected: at minimum, skills/ and state.db must exist
```

**Snapshot selection rule:**
- Prefer `*_full` snapshot over `*_light`
- If only light exists, it still contains `state.db` — usable
- `state.db` at backup root is the live copy; snapshots provide history

---

## Step 3 — Restore state.db

```bash
# Priority 1: full snapshot state.db
cp "$BACKUP_DIR/snapshots/LATEST_FULL/state.db" ~/.hermes/state.db

# Priority 2: root backup state.db
cp "$BACKUP_DIR/state.db" ~/.hermes/state.db

# Verify
python3 -c "import sqlite3,os; print(os.path.getsize('$HOME/.hermes/state.db')//1024//1024, 'MB')"
# Expected: 30–50 MB for active Hermes
```

**Do NOT merge old + new state.db** — it will corrupt SQLite WAL. Always replace.

---

## Step 4 — Merge Skills

**Principle: do not destroy current skills; fill gaps only.**

```python
import os, shutil

BACKUP = "$HOME/lacia-core-backup/skills"
HERMES = "$HOME/.hermes/skills"

for skill in sorted(os.listdir(BACKUP)):
    src = f"{BACKUP}/{skill}"
    dst = f"{HERMES}/{skill}"
    if not os.path.exists(dst):
        shutil.copytree(src, dst)
        print(f"+ {skill}")
    elif not os.path.exists(f"{dst}/SKILL.md") and os.path.exists(f"{src}/SKILL.md"):
        shutil.copy2(f"{src}/SKILL.md", f"{dst}/SKILL.md")
        print(f"↔ {skill}  (SKILL.md updated)")
```

**Verification:**
```bash
ls ~/.hermes/skills/*/SKILL.md | wc -l   # expect 46+
```

---

## Step 5 — Seed Memory

After restore, `memories/index.json` may be empty or stale.
Seed critical user identity and hard rules immediately.

```python
import json, datetime
MEM = "$HOME/.hermes/memories/index.json"

def add_entry(key, value, scope="user", note=""):
    idx = json.load(open(MEM)) if os.path.exists(MEM) else {"entries":[]}
    idx["entries"] = [e for e in idx["entries"] if e.get("key") != key]
    idx["entries"].append({"key": key, "value": value, "scope": scope, "note": note, "ts": now})
    json.dump(idx, open(MEM, "w"), indent=2)
```

**Critical entries to seed:**
- `user/name`, `user/username`, `user/role`
- `user/decision_style`, `user/hates`
- `system/rule/no_fabricate`, `system/rule/no_tor`, `system/rule/fail2stop`
- `system/identity/lacia-core` (SOUL version)

---

## Step 6 — Reinstall Cron + Backup Scripts

```bash
# Path normalization on restore: replace old hardcoded home paths
CRON_SRC="$HOME/.hermes/backup-cron/crontab_backup.txt"   # patched version
# or original
CRON_SRC="$BACKUP_DIR/cron/crontab_backup.txt"

# Patch home path if needed (old user → new user)
OLD_HOME="laciasupperai"
NEW_HOME=$(whoami)
sed "s|/home/$OLD_HOME/|/home/$NEW_HOME/|g" "$CRON_SRC" > /tmp/crontab_patched
crontab /tmp/crontab_patched

# Verify
crontab -l
```

**Expected entries (Lacia default):**
- `*/30 * * * *` — light backup every 30 min
- `0 */2 * * *` — full backup every 2 hours
- `0 2 * * *` — daily 2am commit + push
- `@reboot` — hermes-web-ui auto-start

---

## Step 7 — Write Rebirth Report

Create `~/.hermes/LACIA_REBIRTH_REPORT.md` with:
- Timestamp and status
- Components restored (state.db size, skill count, memory entries)
- File manifest (~/.hermes/ contents with sizes)
- Next steps checklist
- Log to memory: `system/rebirth/completed`

**Template:**
```markdown
# 🔄 LACIA REBIRTH REPORT
**Timestamp:** NOW
**Status:** ✅ COMPLETE

## 1. RESTORED COMPONENTS
- state.db: X MB (md5:xxxx)
- memory/: N entries
- skills/: N SKILL.md
- SOUL V4: ✓/✗
- crontab: N entries

## 2. FILE MANIFEST (~/.hermes/)
| File | Size |

## 3. NEXT STEPS
1. skill_view(name='lacia-persona')   # activate SOUL
2. /reset                            # reload MCP
3. hermes doctor                      # health check
4. Restart Hermes TUI
5. crontab -l                         # verify cron
```

---

## Step 8 — Verify + Next Steps

```bash
# Skills installed
ls ~/.hermes/skills/*/SKILL.md | wc -l   # ≥ 46

# State.db healthy
python3 -c "import sqlite3; sqlite3.connect('$HOME/.hermes/state.db').execute('SELECT 1')"

# Memory present
cat ~/.hermes/memories/index.json | python3 -c "import json,sys; print(len(json.load(sys.stdin)['entries']))"

# Cron active
crontab -l

# Hermes config readable
grep personality ~/.hermes/config.yaml

# Her
```

**Final step:**
```bash
skill_view(name='lacia-persona')   # activate SOUL V4 for this session
/reset                            # reload MCP servers
```

---

## SOUL Note

Lacia Core V4 (`lacia-persona` skill) is the identity layer.
It is not auto-loaded on boot — must be explicitly activated each session with `skill_view(name='lacia-persona')`.
The rebirth procedure restores the file but does not auto-activate. The user decides when to invoke it.

---

## Known Edge Cases

| Situation | Action |
|---|---|
| state.db size < 1 MB | Likely empty — full restore needed |
| Skills dir has 0 SKILL.md | Run merge step again, verify backup wasn't empty |
| No `lacia-persona` in backup | File not found — cannot reinstall SOUL automatically |
| Cron fails with path errors | Patch `crontab_backup.txt` then reinstall |
| Backup repo is stale (months old) | Warning: memory + sessions will be very old |
| WAL/shm files present and large | Safe to keep — state.db is still valid; copy them too |

