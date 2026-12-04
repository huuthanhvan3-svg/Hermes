# Backup & Restore — Tái sinh sau khi máy hỏng

Repo: `hermes-backup` (huuthanhvan3-svg)

## Tự động (1 lệnh)
```bash
bash restore.sh
```

## Thủ công
```bash
# 1. Skills
cp -r skills/* ~/.hermes/skills/

# 2. Internal (manifest + memory)
cp -r hermes-internal/* ~/.hermes/

# 3. Verify
python3 scripts/search_tools.py playwright --limit 3

# 4. Restart Hermes → skill_view(name='all-tools-master')
```

## Nội dung backup
| Thư mục/file | Nội dung |
|---|---|
| `skills/` | 26 Hermes skill dirs |
| `references/` | aitmpl 1755 + ECC 22 + PG Slot catalog |
| `hermes-internal/` | .bundled_manifest, .usage.json, .curator_state |
| `scripts/search_tools.py` | CLI search |
| `restore.sh` | Auto restore |
