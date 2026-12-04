# Rebirth Report Template

After every successful resurrect, write `~/.hermes/LACIA_REBIRTH_REPORT.md`.

## Required Sections

```markdown
# 🔄 LACIA REBIRTH REPORT
**Timestamp:** NOW (ISO 8601)
**Status:** ✅ COMPLETE

---

## 1. RESTORED COMPONENTS

- **state.db**: restored (X MB · md5:xxxx)
- **memory/**: N entries
- **skills/**: N SKILL.md files (N dirs)
- **SOUL V4 (lacia-persona)**: ✓ installed
  - version: V4 (v2.1.0)
  - author: Lacia / Chủ nhân
- **User**: Huu Thanh Van (lacia)
- **crontab**: N entries installed

---

## 2. RESTORED FILES MANIFEST (~/.hermes/)

| File | Size |
|------|------|
| `config.yaml` | 13 KB |
| `state.db` | 38 MB |
...

---

## 3. NEXT STEPS

1. `skill_view(name='lacia-persona')` — activate SOUL V4 for this session
2. `/reset` — reload MCP servers
3. `hermes doctor` — verify system health
4. Restart Hermes TUI
5. `crontab -l` — confirm backup cron

---

*Lacia Resurrection · YYYY-MM-DD · V4 · N skills · N memory entries · SOUL installed*
```

## Generating the Report (Python snippet)

```python
import os, json, glob, hashlib, subprocess, datetime

HV = os.path.expanduser("~/.hermes")
now = datetime.datetime.now().isoformat()

# Collect stats
skill_mds = glob.glob(f"{HV}/skills/*/SKILL.md")
mem_entries = json.load(open(f"{HV}/memories/index.json"))["entries"] if os.path.exists(f"{HV}/memories/index.json") else []
state_sz = os.path.getsize(f"{HV}/state.db") // 1024 // 1024
state_md5 = hashlib.md5(open(f"{HV}/state.db", "rb").read()).hexdigest()[:12]

lines = [
    f"# 🔄 LACIA REBIRTH REPORT",
    f"**Timestamp:** {now}",
    "**Status:** ✅ COMPLETE",
    "",
    "---", "",
    "## 1. RESTORED COMPONENTS", "",
    f"- **state.db**: restored ({state_sz} MB · md5:{state_md5})",
    f"- **memory/**: {len(mem_entries)} entries",
    f"- **skills/**: {len(skill_mds)} SKILL.md files",
    f"- **skill dirs**: {len(os.listdir(f'{HV}/skills'))}",
    f"- **SOUL V4**: ✓ installed",
    f"- **crontab**: {cron_count} entries",
    "---", "",
    "## 2. FILE MANIFEST", "",
    "| File | Size |",
    "|------|------|",
    *[f"| `{f}` | {sz} KB |" for f, sz in sorted(file_sizes.items())],
    "---", "",
]
```

---

*Part of `lacia-resurrection` skill. Session: 2026-05-20.*
