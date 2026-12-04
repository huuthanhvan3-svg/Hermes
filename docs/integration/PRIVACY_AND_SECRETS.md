# Privacy & secrets

## Target là public

`huuthanhvan3-svg/Hermes` là **public**. Mọi nội dung đẩy lên branch đều có thể bị ai đó đọc.
Vì vậy: không DB, không snapshot, không user_backup, không session, không log, không credential.

## Đã loại

- `snapshots/**` (76 file, gồm các `state.db` ~60 MB) — dữ liệu trạng thái.
- `user_backup/**` — dữ liệu người dùng.
- `*.db`, `*.sqlite` (2 file) — DB trạng thái.
- `restore.sh`, `restore_all.sh`, `hermes_backup.sh`, `hermes_backup_manager.py` (8 file) — script
  tự push/ghi đè/thay crontab; không đưa vào repo public.
- `cron/**` (1 file) — lịch chạy tự động.
- `.env`, credential-like names.

## Redaction

**19** vị trí có giá trị bí mật/Token đã được thay bằng `<REDACTED>` trong bản tích hợp:
- `lacia-core-backup/built-in/mcp/native-mcp/SKILL.md` — bearer_token
- `hermes-backup/skills/security/pentest-methodology/SKILL.md` — bearer_token
- `hermes-backup/skills/security/pentest-methodology/references/apk-analysis-pgslot-hacker.md` — hardcoded_third_party_token
- `hermes-backup/skills/security/pentest-methodology/references/pgslot-api-deep-dive-20260515.md` — hardcoded_third_party_token
- `hermes-backup/skills/security/pentest-methodology/references/pgslot-api-discovery.md` — bearer_token
- `hermes-backup/skills/security/pentest-methodology/references/pgslot-api-discovery.md` — hardcoded_third_party_token
- `hermes-backup/skills/security/pentest-methodology/references/pgslot-session-20260515.md` — bearer_token
- `hermes-backup/skills/security/pentest-methodology/references/pgslot-session-20260515.md` — hardcoded_third_party_token
- `hermes-backup/skills/security/pentest-methodology/references/pgslot-three-tab-architecture.md` — bearer_token
- `hermes-backup/skills/security/pentest-methodology/references/pgslot-three-tab-architecture.md` — hardcoded_third_party_token
- `hermes-backup/skills/software-development/casino-app-analysis/references/pgslot-apk-family.md` — hardcoded_third_party_token
- `hermes-backup/skills/software-development/casino-app-analysis/references/pgslot-bet-levels-analysis.md` — hardcoded_third_party_token
- `hermes-backup/skills/software-development/casino-app-analysis/references/pgslot-data-model.md` — hardcoded_third_party_token
- `hermes-backup/skills/software-development/casino-app-analysis/references/pgslot-v5-complete-analysis.md` — hardcoded_third_party_token
- `lacia-core-backup/references/aitmpl-full-catalog.json` — bearer_token
- `lacia-memory/references/ad-pentest-mastery.md` — generic_assignment
- `lacia-memory/references/aws-pentest-mastery.md` — generic_assignment
- `lacia-core-backup/references/aitmpl-full-catalog.json` — bearer_token
- `hermes-backup/references/aitmpl-full-catalog.json` — bearer_token

Các file bao gồm catalog kỹ thuật và ghi chú pentest có token/từ khóa hardcode. Giá trị gốc không được in ra.
Nguồn gốc (private) vẫn giữ; nếu cần, xem trong repo nguồn bằng quyền của bạn.

## Bị loại sau khi review (commit follow-up)

- `source-archive/lacia-core-backup/config.yaml` — **runtime config gốc**, không đưa vào theo §6.
  Đã phát hiện khi rà cây sau lần push đầu và được loại ở commit follow-up (không force-push).
  File này không chứa secret theo scan strict, nhưng vẫn bị loại vì là cấu hình runtime chưa kiểm tra.
  Vì vậy tổng số loại trừ là **89**, và số file duy nhất trong cây là **1.235**.

## Kiểm tra lại

- Không còn `*.db`/`*.sqlite`/`snapshots`/`user_backup` trong cây (xem TEST_REPORT).
- Secret scan lại toàn bộ cây: nếu còn hit, branch không được push.
