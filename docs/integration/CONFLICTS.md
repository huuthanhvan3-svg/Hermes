# Conflict resolution

## Đã xử lý

1. **README.md** — ba phiên bản khác nhau (core, memory, hermes). Chọn README trung tâm mới; ba bản gốc
   được giữ trong `source-archive/<repo>/README.md` để bảo toàn provenance.
2. **.gitignore** — core (168 B) và memory (110 B) khác nhau. Tạo `.gitignore` thống nhất ở root;
   cả hai bản gốc được giữ trong `source-archive/`.
3. **lacia-persona/SKILL.md** — core v3.0.0 (10,237 B) vs hermes v2.1.0 (11,599 B).
   Quy tắc §7.2: **v3.0.0 là canonical**, v2.1.0 chỉ là tham chiếu lịch sử tại
   `docs/integration/legacy/lacia-persona-v2.1.0.SKILL.md` (ngoài đường dẫn nạp skill).
4. **Skills trùng logical path** — ưu tiên core; các competitor được ghi trong `SKILL_REGISTRY.json`.
5. **Duplicate nội dung** — 775 nhóm hash trùng giữa các repo; chỉ giữ một bản, ghi `dedup`.

## Chưa xử lý / cần PRINCIPAL

- Không có xung đột bất khả kháng. Nếu PRINCIPAL muốn giữ bản hermes của kỹ năng nào, ghi rõ tên kỹ năng
  và lý do; hiện tại đã áp dụng ưu tiên core cho mọi trùng logical path.
- File `lacia_memory.py` gốc có lỗi tiềm ẩn: `shutil.copy2("~/LACIA_ULTIMATE_CORE.md")` có thể ném lỗi
  nếu file không tồn tại. Bản vá đã bỏ cả block tự động, nên lỗi này không còn đường thực thi trong nightly.

## Quyết định an toàn (không phải xung đột nội dung)

- Loại `restore.sh`, `restore_all.sh`, `hermes_backup.sh`, `hermes_backup_manager.py` khỏi repo public:
  chúng ghi đè skill/config/thay crontab hoặc tự push. Không sao chép nguyên trạng thành lệnh cài đặt.
- Loại `snapshots/**`, `user_backup/**`, `*.db`, `*.sqlite`, `.env`, log/session: dữ liệu trạng thái/cá nhân.
