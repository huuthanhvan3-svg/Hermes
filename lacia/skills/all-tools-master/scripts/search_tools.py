#!/usr/bin/env python3
"""
search_tools.py — Tìm kiếm tools trong aitmpl + ECC catalog.
Usage:
  search_tools.py playwright          # search keyword
  search_tools.py --type skills api   # filter by type + keyword
  search_tools.py --list-all          # liệt kê tất cả
  search_tools.py --category browser_automation
"""
import json, sys, os, argparse
from pathlib import Path

SKILL_DIR = Path.home() / ".hermes/skills/all-tools-master"
CATALOG = SKILL_DIR / "references/aitmpl-full-catalog.json"
ECC_INDEX = SKILL_DIR / "references/ecc-skills-index.json"

def load_catalog():
    if not CATALOG.exists():
        print(f"[ERROR] Catalog not found: {CATALOG}")
        sys.exit(1)
    with open(CATALOG) as f:
        return json.load(f)

def search(keyword, comp_type=None, category=None, limit=20):
    data = load_catalog()
    results = []
    for item in data:
        if comp_type and item['type'] != comp_type:
            continue
        if category and item.get('category','') != category:
            continue
        text = (item['name'] + ' ' + item.get('description','')).lower()
        if keyword.lower() in text:
            results.append(item)
    return results[:limit]

def format_item(item):
    return f"[{item['type']}] {item['name']} [{item.get('category','')}]\n  {item.get('description','')[:120]}"

def main():
    parser = argparse.ArgumentParser(description="Search aitmpl + ECC tool catalog")
    parser.add_argument("keyword", nargs="?", help="Search keyword")
    parser.add_argument("--type", choices=["agent","command","mcp","skill","setting","hook"], help="Filter by type")
    parser.add_argument("--category", help="Filter by category (e.g. browser_automation, security, web-data)")
    parser.add_argument("--list-all", action="store_true", help="List all tools")
    parser.add_argument("--limit", type=int, default=20, help="Max results")
    parser.add_argument("--ecc", action="store_true", help="Show ECC profiles only")
    args = parser.parse_args()

    if args.ecc:
        with open(ECC_INDEX) as f:
            ecc = json.load(f)
        for name, info in ecc.items():
            print(f"\n=== {name} ({len(info['skills'])} skills) ===")
            print(f"  {info['description']}")
            print(f"  install: {info['install']}")
            for s in info['skills']:
                print(f"  | {s}")
        return

    if args.list_all:
        data = load_catalog()
        for item in data[:args.limit]:
            print(f"[{item['type']}] {item['name']} [{item.get('category','')}]")
        print(f"\n... ({len(data)} total). Use --limit N to see more.")
        return

    if not args.keyword:
        parser.print_help()
        return

    results = search(args.keyword, args.type, args.category, args.limit)
    if results:
        print(f"Found {len(results)} results for '{args.keyword}':\n")
        for r in results:
            print(format_item(r))
    else:
        print(f"No results for '{args.keyword}'")

if __name__ == "__main__":
    main()
