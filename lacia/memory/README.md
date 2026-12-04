# Memory module

Hai module nguồn: `lacia_memory.py` (SQLite CLI: decisions, patterns, predictions, edges, daily logs)
và `lacia_evolution.py` (calibration, conscience, pattern mining).

## Thay đổi so với nguồn (bắt buộc)

1. **Không side-effect khi import.** Bản gốc gọi `os.makedirs` ở cấp module. Bản này chỉ tạo thư mục
   khi có hoạt động (`get_conn` / `log_engine` / `save_checked_sessions`).
2. **Không tự `git push` / không tự copy DB vào repo backup.** Đoạn "GitHub backup" đã bị thay bằng
   comment policy. Sao lưu thủ công phải do người dùng chạy sau review.
3. **Không tự patch skill.** `lacia_evolution.py` có hằng số `SKILL_LACIA` nhưng không viết vào đó.
4. Đường dẫn mặc định vẫn `~/.lacia-memory` (tương thích), nhưng mọi đường dẫn ghi đều phải qua hàm/điểm
   kiểm soát; không hard-code `~/.hermes/sessions` khi ghi dữ liệu.

## Không đưa vào repo

`*.db`, `*.sqlite`, `snapshots/**`, `user_backup/**`, session, log, backup `.db`. Repo chỉ chứa code + schema.

## Kiểm thử

Xem `docs/integration/TEST_REPORT.md` (import-safety, py_compile, secret scan).
