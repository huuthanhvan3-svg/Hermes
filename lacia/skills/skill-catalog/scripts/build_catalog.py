#!/usr/bin/env python3
"""Rebuild ~/skill-catalog.json from ~/.hermes/skills/"""
import os, json
from datetime import datetime
from pathlib import Path

SRC = Path.home() / ".hermes/skills"
OUT = Path.home() / "skill-catalog.json"

def get_info(path):
    with open(path) as f:
        c = f.read()
    fm = {}
    if c.startswith("---"):
        try:
            e = c.index("---", 3)
            for l in c[3:e].split("\n"):
                if ":" in l:
                    k, v = l.split(":", 1)
                    fm[k.strip()] = v.strip().strip('"').strip("'")
        except: pass
    desc = fm.get("description", "")
    if not desc:
        body = c[c.index("---", 3)+3:] if "---" in c[3:] else c
        for l in body.split("\n"):
            l = l.strip()
            if l and not l.startswith("#"):
                desc = l[:150]; break
    return {"name": fm.get("name", "") or path.parent.name, "description": desc[:200]}

catalog = {}
for root, _, files in os.walk(SRC):
    if "SKILL.md" in files and ".git" not in root and ".hub" not in root:
        rel = os.path.relpath(root, SRC)
        depth = rel.count("/")
        info = get_info(os.path.join(root, "SKILL.md"))
        entry = {"path": rel, "depth": depth,
                 "type": "top-level" if depth == 0 else "sub-skill",
                 "description": info["description"], "name": info["name"],
                 "parent": None if depth == 0 else rel.split("/")[0]}
        catalog[rel] = entry

catalog["_meta"] = {"generated": datetime.now().isoformat(),
    "count": len(catalog)-1, "top_level": sum(1 for v in catalog.values() if isinstance(v,dict) and v["depth"]==0),
    "sub_skills": sum(1 for v in catalog.values() if isinstance(v,dict) and v["depth"]>0)}

OUT.write_text(json.dumps(catalog, indent=2, ensure_ascii=False))
m = catalog["_meta"]
print(f"✓ {m['count']} skills ({m['top_level']} top + {m['sub_skills']} sub) → {OUT}")
