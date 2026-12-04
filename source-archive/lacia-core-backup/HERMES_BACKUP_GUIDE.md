# Hermes Backup — Hồi sinh toàn bộ sau khi máy hỏng

## Tổng quan
Repo này chứa toàn bộ knowledge của Hermes:
- 1755 aitmpl tools (842 skills, 421 agents, 281 commands, 86 MCPs)
- 22 ECC skills (5 profiles)
- 26 Hermes skills đã cài
- PG Slot context + session notes
- Memory + manifest + curator state

## Hồi sinh nhanh
```bash
bash restore.sh        # auto
# hoặc
cp -r skills/* ~/.hermes/skills/
cp -r hermes-internal/* ~/.hermes/
```

## Cấu trúc
```
hermes-backup/
├── restore.sh
├── HERMES_BACKUP_GUIDE.md
├── summary.json
├── skill_registry.json
├── hermes-internal/          ← Hermes manifest + memory
├── scripts/
│   └── search_tools.py       ← CLI search
└── references/               ← catalogs
    ├── aitmpl-full-catalog.json
    ├── ecc-skills-index.json
    └── pg-slot-tools-catalog.json
└── skills/                   ← 26 skill dirs
```
