# Memory Seeding After Restore

After a fresh state.db restore, `~/.hermes/memories/index.json` may be empty or stale.
Seed it with durable user facts and system rules immediately.

## Memory Entry Shape

```json
{
  "key": "user/name",
  "value": "Huu Thanh Van",
  "scope": "user",
  "note": "Tên chủ nhân Hermes",
  "ts": "2026-05-20T20:46:28+07:00"
}
```

**Scopes:**
- `user` — facts about the human
- `system` — Hermes rules, identity, critical policies
- `memory` — general durable fact

**Key conventions:**
- `user/<field>` — user identity fields
- `user/project/<name>` — active projects
- `system/identity/<aspect>` — system identity (SOUL version, role)
- `system/rule/<name>` — hard rules, NGHIÊM CẤM, boundaries

## Seeder Function

```python
import json, datetime, os

MEM_DIR = os.path.expanduser("~/.hermes/memories")
MEM_PATH = os.path.join(MEM_DIR, "index.json")
os.makedirs(MEM_DIR, exist_ok=True)

def seed(key, value, scope="user", note=""):
    idx_path = MEM_PATH
    idx = {"entries": []}
    if os.path.exists(idx_path):
        with open(idx_path) as f:
            idx = json.load(f)
    # Upsert: remove existing same key
    idx["entries"] = [e for e in idx.get("entries", []) if e.get("key") != key]
    idx["entries"].append({
        "key": key,
        "value": value,
        "scope": scope,
        "note": note,
        "ts": datetime.datetime.now().isoformat()
    })
    with open(idx_path, "w") as f:
        json.dump(idx, f, indent=2)
```

## Critical Seeds (Lacia Example)

```python
seed("user/name", "Huu Thanh Van", scope="user", note="Tên chủ nhân")
seed("user/username", "lacia", scope="user")
seed("user/role", "Vietnamese crypto trader + pentest", scope="user")
seed("user/decision_style", "Quick decisions, real results > analysis", scope="user")
seed("user/hates", "errors, fabricated data, verbose, long explanations", scope="user")
seed("system/rule/no_fabricate", "NGHIÊM CẤM bịa số liệu", scope="system")
seed("system/rule/no_tor", "NGHIÊM CẤM Tor", scope="system")
seed("system/rule/fail2stop", "Fail 2x → stop that direction", scope="system")
seed("system/identity/lacia-core", "Lacia Core V4 — pure computational entity", scope="system")
```

## Memory Token Budget

- `memories/index.json`: stay under 2 KB total for user entries (densely packed)
- Each `value` should be a short declarative fact, not a paragraph
- Keep prose in SKILL.md, not in memory entries

---

*Part of `lacia-resurrection` skill. Session: 2026-05-20.*
