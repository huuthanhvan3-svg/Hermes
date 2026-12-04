# Skills

Thư mục này chứa **một bản chuẩn cho mỗi logical path** của kỹ năng, ưu tiên `lacia-core-backup`
trước `hermes-backup`, sau đó `lacia-memory`. Danh sách chuẩn duy nhất là `SKILL_REGISTRY.json`.

- Số kỹ năng chuẩn: **232**
- Có competitor (cùng logical path, nội dung khác, đã chọn ưu tiên): **133**
- `lacia-persona`: bản chuẩn v3.0.0 từ core; v2.1.0 chỉ nằm trong `docs/integration/legacy/`.

## Cách nạp

Chỉ trỏ runtime tới `lacia/skills/`. Không copy `source-archive/` vào skills đang chạy.
Không tạo registry thứ hai. Khi thêm kỹ năng, cập nhật registry cùng commit.

## Xung đột

Xem `docs/integration/CONFLICTS.md`. Không tự động nạp hai kỹ năng cùng chức năng.
