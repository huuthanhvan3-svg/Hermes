#!/usr/bin/env python3
"""Search skills in ~/skill-catalog.json by keyword."""
import json, sys
from pathlib import Path

CAT = Path.home() / "skill-catalog.json"

def search(query, limit=10):
    with open(CAT) as f:
        catalog = json.load(f)
    
    q = query.lower()
    results = []
    for key, entry in catalog.items():
        if key == "_meta": continue
        desc = entry.get("description", "").lower()
        name = entry.get("name", "").lower()
        path = entry.get("path", "").lower()
        score = 0
        if q in name: score = 3
        elif path.startswith(q): score = 2
        elif q in desc: score = 1
        if score > 0:
            results.append((score, entry))
    results.sort(key=lambda x: -x[0])
    return [e for _, e in results[:limit]]

if __name__ == "__main__":
    q = sys.argv[1] if len(sys.argv) > 1 else "diagram"
    hits = search(q)
    if not hits:
        print(f"No skill found for: {q}")
    for r in hits:
        tag = "[TOP]" if r.get("depth") == 0 else "[SUB]"
        par = f" ({r.get('parent')})" if r.get("parent") else ""
        print(f"  {tag} {r.get('name')}{par}")
        print(f"      Path: {r.get('path')}")
        print(f"      Desc: {r.get('description')[:120]}")
        print()
