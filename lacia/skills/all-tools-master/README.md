# All Tools Master — Hermes Skill

Master catalog 1912 tools (1755 aitmpl + 157 ECC) để tái sinh máy không cần học lại.

## Tái sinh sau khi máy hỏng

```bash
# 1. Clone skill repo này
git clone <your-repo-url> ~/.hermes/skills/all-tools-master

# 2. Chạy setup
bash ~/.hermes/skills/all-tools-master/scripts/setup_all.sh

# 3. Search từ CLI
python3 ~/.hermes/skills/all-tools-master/scripts/search_tools.py playwright
```

## File structure

```
all-tools-master/
├── SKILL.md                        ← full catalog + search logic
├── README.md                       ← this file
├── scripts/
│   ├── search_tools.py             ← CLI search
│   └── setup_all.sh                ← one-shot setup
└── references/
    ├── aitmpl-full-catalog.json    ← 1755 items (1MB)
    ├── pg-slot-tools-catalog.json  ← 29 tools PG-specific
    └── ecc-skills-index.json       ← 5 ECC profiles
```

## Search từ Hermes

```
skill_view(name='all-tools-master')
```

## Cài đặt git cho Hermes self-host

Clone vào `~/.hermes/skills/` để Hermes tự động tìm thấy.
Hoặc để ở bất kỳ đâu, gọi bằng `skill_view(name='all-tools-master')`.

## License

MIT — dùng tự do.
