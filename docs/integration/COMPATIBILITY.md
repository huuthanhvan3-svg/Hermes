# Runtime compatibility

## Môi trường quan sát được (máy chạy agent này)

- Hermes Agent **v0.23.6+2.g9b620a2.dirty** (2026.9.24), install: `/home/drstone49/.hermes/hermes-agent`
- Python: 3.13.5 (system), 3.14.9 (tool runtime)
- Git: HTTPS, credential helper đang hoạt động

## Tương thích

| Component | Trạng thái | Ghi chú |
|---|---|---|
| Python modules memory | Tương thích cú pháp | đã `py_compile`; cần test import sandbox |
| Skill format (frontmatter) | Tương thích | 232 skill, một bản/logical path |
| Schema SQLite | Tương thích | chỉ tài liệu, không khôi phục DB |
| Hermes config | Chưa kiểm chứng đầy đủ | chỉ có `config.example.yaml` khung |
| Live `~/.hermes` | **Không sửa** | ngoài phạm vi integration |

## Xung đột tiềm ẩn

1. **Skill discovery:** nếu trỏ root skills sang `lacia/skills`, phải tách registry khỏi `~/.hermes/skills`.
2. **Persona:** `lacia-persona` hiện là loader; nếu runtime nạp cả hai (wrapper + canonical) sẽ trùng.
3. **Memory path:** `~/.lacia-memory` có thể đã tồn tại với DB cũ; code mới không tự đọc DB này trong repo.
4. **Dependency:** memory dùng stdlib (`sqlite3`, `json`, `os`); không cần dependency mới.

## Bước trước khi cài vào runtime

1. PRINCIPAL xác nhận nên trỏ skills/persona/config hay chỉ thêm tài liệu.
2. Sao lưu `~/.hermes` và `~/.lacia-memory`.
3. Cài lát cấu trúc + chạy test; có rollback.
4. Không bật cron/auto-backup.
