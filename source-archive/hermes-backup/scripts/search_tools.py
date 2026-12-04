#!/usr/bin/env python3
"""Tìm kiếm tools trong aitmpl (1755) + ECC (5 profiles).
Usage:
  search_tools.py playwright              # search keyword
  search_tools.py --type skills security  # filter type + keyword
  search_tools.py --category security     # filter category
  search_tools.py --list-all | head -50   # all tools
  search_tools.py --ecc                   # ECC profiles only
"""
import json, sys, argparse
from pathlib import Path

SCRIPT_DIR = Path(__file__).parent
CATALOG = SCRIPT_DIR.parent / "references" / "aitmpl-full-catalog.json"
ECC_INDEX = SCRIPT_DIR.parent / "references" / "ecc-skills-index.json"

def load_json(p):
    if not p.exists():
        print(f"[ERROR] {p} not found"); sys.exit(1)
    with open(p) as f: return json.load(f)

def search(keyword, ctype=None, cat=None, limit=20):
    data = load_json(CATALOG)
    res = []
    for item in data:
        if ctype and item['type'] != ctype: continue
        if cat and item.get('category','') != cat: continue
        text = (item['name'] + ' ' + item.get('description','')).lower()
        if keyword.lower() in text: res.append(item)
    return res[:limit]

def main():
    p = argparse.ArgumentParser()
    p.add_argument('keyword', nargs='?')
    p.add_argument('--type', choices=['agent','command','mcp','skill','setting','hook'])
    p.add_argument('--category')
    p.add_argument('--list-all', action='store_true')
    p.add_argument('--limit', type=int, default=20)
    p.add_argument('--ecc', action='store_true')
    args = p.parse_args()

    if args.ecc:
        ecc = load_json(ECC_INDEX)
        for name, info in ecc.items():
            print(f"\n=== {name} ===")
            print(f"  {info['description']}")
            print(f"  install: {info['install']}")
            for s in info['skills']: print(f"  | {s}")
        return

    if args.list_all:
        data = load_json(CATALOG)
        for item in data[:args.limit]: print(f"[{item['type']}] {item['name']}")
        print(f"\n... ({len(data)} total)")
        return

    if not args.keyword:
        p.print_help(); return
    res = search(args.keyword, args.type, args.category, args.limit)
    if res:
        print(f"Found {len(res)} for '{args.keyword}':")
        for r in res:
            desc = r.get('description','')[:120]
            print(f"  [{r['type']}] {r['name']} [{r.get('category','')}]\n    {desc}")
    else:
        print(f"No results for '{args.keyword}'")

if __name__ == '__main__':
    main()
