# Lacia Core Backup — Hermes Agent Full Restore

## 📦 Repo chứa toàn bộ dữ liệu cần để tái sinh Hermes Agent sau khi hư máy.

## 🚀 Restore trong 1 lệnh

```bash
# Clone backup repo
git clone https://github.com/huuthanhvan3-svg/lacia-core-backup.git ~/lacia_backup_repo

# Chạy restore
bash ~/lacia_backup_repo/restore_all.sh
```

## 📋 Restore script sẽ làm:

| Bước | Hành động |
|------|-----------|
| 1 | Restore ~/.hermes/skills/ (81 skills) |
| 2 | Restore config.yaml + .env.example |
| 3 | Restore state.db |
| 4 | Restore crontab entries |
| 5 | Restore hermes_backup.sh, hermes_backup_manager.py |
| 6 | Set hermes-web-ui cron @reboot |
| 7 | Verify + hướng dẫn tiếp theo |

## ⚠️ Sau restore cần làm thủ công:

1. **API keys** — nếu .env không có sẵn, thêm keys theo dạng:
   ```bash
   export OPENROUTER_API_KEY=...
   export TELEGRAM_BOT_TOKEN=...
   export GITHUB_TOKEN=...
   ```
2. **hermes-web-ui** — chạy `hermes-web-ui start` nếu cần
3. **Re-pair Telegram** — chạy `hermes pairing approve telegram <code>`
4. **/reset** trong Hermes session để load MCP servers mới

## 🔄 Backup tự động (đang chạy)

| Loại | Lịch | Ghi |
|------|------|-----|
| Light | mỗi 30 phút | state.db (40MB, nhanh) |
| Full | mỗi 2 giờ | state.db + config + skills |

Logs: `~/backup.log`, `~/backup_light.log`, `~/backup_full.log`

## 📁 Cấu trúc repo

```
lacia-backup-repo/
├── restore_all.sh        ← chạy lệnh này để hồi sinh
├── config.yaml           ← Hermes config
├── state.db              ← session + memory DB
├── skills/               ← 81 skills (SKILL.md + assets)
├── snapshots/            ← backup snapshot (tuần tự)
├── cron/                 ← crontab entries
├── scripts/              ← hermes_backup.sh, hermes_backup_manager.py
└── .env.example          ← template, không chứa keys thật
```

## 🧪 Test restore (an toàn)

```bash
# Tạo thư mục test riêng
mkdir -p ~/test_restore && cd ~/test_restore
git clone https://github.com/robbyrussell/oh-my-zsh.git ~/test_restore/zsh

# Dry run xem restore_all.sh sẽ làm gì (không sửa gì cả)
bash ~/lacia_backup_repo/restore_all.sh --dry-run   # nếu script hỗ trợ
```

(Nếu không có dry-run, hãy backup thêm 1 lần trước khi test thật!)
