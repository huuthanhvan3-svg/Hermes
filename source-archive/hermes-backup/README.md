# Hermes Backup — Hồi sinh toàn bộ sau khi máy hỏng

## Kích thước & nội dung
- **1755 tools** aitmpl catalog (842 skills, 421 agents, 281 commands, 86 MCPs)
- **22+ ECC skills** qua 5 profiles
- **26+ Hermes skills** đã cài (all-tools-master, creative, mcp, mlops, etc.)
- **PG Slot context**: 3 games, fake/real API fields, RE strategy

## Cấu trúc
```
hermes-backup/
├── README.md                  ← hướng dẫn hồi sinh
├── RESTORE.md                 ← lệnh restore nhanh
├── restore.sh                 ← script auto restore
├── summary.json               ← metadata + catalog stats
├── skill_registry.json        ← index tất cả skills
├── scripts/
│   └── search_tools.py        ← CLI search tools
├── references/
│   ├── aitmpl-full-catalog.json   ← 1755 items
│   ├── ecc-skills-index.json          ← ECC profiles
│   └── pg-slot-tools-catalog.json     ← PG-specific
└── skills/                    ← tất cả Hermes skills (26 dirs)
```

## Hồi sinh nhanh
```bash
# Clone/sao chép repo vào thư mục hermes skills
cp -r skills/* ~/.hermes/skills/

# Hoặc chạy restore script
bash restore.sh
```

## Search tools
```bash
python3 scripts/search_tools.py playwright
python3 scripts/search_tools.py --category security
python3 scripts/search_tools.py --ecc
```

## Lưu ý
- aitmpl catalog lấy từ `davila7/claude-code-templates` (MIT)
- ECC Tools catalog lấy từ `ecc.tools` (MIT)
- PG Slot context lưu từ session nghiên cứu
