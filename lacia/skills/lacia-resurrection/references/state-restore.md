# state.db Restore Procedure

`state.db` is a SQLite database containing Hermes sessions, memory, and runtime state.
It uses WAL (Write-Ahead Logging) — always replace the whole file, never merge.

## Restore Priority

```
1. snapshot/*_full/state.db   ← preferred, most complete
2. snapshot/*_light/state.db  ← smaller but valid
3. backup root state.db        ← live copy from last push
```

## Single-File Replace

```bash
# Copy (atomic copy, preserves metadata)
cp --preserve=all "$BACKUP_DIR/snapshots/LATEST_FULL/state.db" ~/.hermes/state.db

# Or with Python (handles WAL rollback if needed)
python3 -c "
import shutil, sqlite3, os
src = '$BACKUP_DIR/snapshots/LATEST_FULL/state.db'
dst = os.path.expanduser('~/.hermes/state.db')
shutil.copy2(src, dst)
con = sqlite3.connect(dst)
con.execute('PRAGMA wal_checkpoint(FULL)')
con.close()
print('state.db restored:', os.path.getsize(dst)//1024//1024, 'MB')
"
```

## WAL / SHM Files

If present alongside `state.db`:
- `state.db-wal` — Write-Ahead Log
- `state.db-shm` — Shared memory index
- `state.db.bak` — Backup copy (Hermes)

**Action:** Also copy these from backup if they exist. They make startup faster by avoiding WAL replay.

```bash
for ext in -wal -shm .bak; do
  [ -f "$BACKUP_DIR/state.db$ext" ] && cp "$BACKUP_DIR/state.db$ext" ~/.hermes/
done
```

## Post-Restore Health Check

```python
python3 -c "
import sqlite3, os
db = os.path.expanduser('~/.hermes/state.db')
sz = os.path.getsize(db)//1024//1024
con = sqlite3.connect(db)
integrity = con.execute('PRAGMA integrity_check').fetchone()[0]
session_count = con.execute('SELECT COUNT(*) FROM sessions').fetchone()[0]
mem_count = con.execute('SELECT COUNT(*) FROM memory_entries').fetchone()[0]
con.close()
print(f'Size: {sz}MB | Integrity: {integrity} | Sessions: {session_count} | Memory entries: {mem_count}')
"
```

**Healthy output:**
```
Size: 38MB | Integrity: ok | Sessions: 142 | Memory entries: 89
```

---

*Part of `lacia-resurrection` skill. Session: 2026-05-20.*
