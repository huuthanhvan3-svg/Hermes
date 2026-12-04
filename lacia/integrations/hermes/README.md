# Tích hợp Hermes

## Kiến trúc được đề xuất (chưa áp dụng)

- **Skills:** `lacia/skills/` là nguồn kỹ năng chuẩn. Hermes đang dùng `~/.hermes/skills`; việc thay đổi
  discovery root là quyết định của PRINCIPAL và phải làm rõ ràng, không tự động.
- **Memory:** code tại `lacia/memory/`, dữ liệu tại `~/.lacia-memory` (mặc định). Không ghi vào repo.
- **Persona:** `lacia/identity/PERSONA.md` (v3.0.0) là canonical; `lacia-persona` skill chỉ là loader.
- **Config:** chỉ có `config.example.yaml` (khung). Không copy `config.yaml` runtime.

## Đường đi xung đột cần kiểm tra trước khi cài

| Thành phần | Đường dẫn hiện có (quan sát) | Xung đột |
|---|---|---|
| Skills | `~/.hermes/skills` | nếu trỏ sang `lacia/skills`, phải tách registry |
| Memory DB | `~/.lacia-memory/lacia_memory.db` | repo không chứa DB |
| Persona | `~/.hermes/skills/productivity/lacia-persona/SKILL.md` | bản này là loader; canonical ở `lacia/identity` |
| Config | `~/.hermes/config.yaml` | không đưa giá trị runtime vào repo |

## Điều kiện tiên quyết

1. Sao lưu cấu hình/skills hiện tại (người dùng thực hiện).
2. Chạy test trong `docs/integration/TEST_REPORT.md`.
3. Cài theo lát cấu trúc, có bước quay lại (rollback) đã định nghĩa.
4. Không bật skill/config mới mà chưa xác nhận phạm vi.
