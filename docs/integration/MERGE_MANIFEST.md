# Merge manifest

## Tóm tắt

- File đã ghi (unique path): **1236**
- Thao tác ghi (có trùng nhẹ do nội dung lồng trong skill): **1533**
- Dung lượng: **66.0 MB**
- Kỹ năng chuẩn: **232**
- Reference file: **43**
- Loại trừ: **88**; redaction: **19**

Chi tiết từng file: `file_manifest.csv` (path, source, action, sha256, bytes).
Bảng nguồn: {"hermes-backup": 209, "lacia-core-backup": 1278, "lacia-memory": 46}.

## Phân loại

- `copied`: đưa vào cây tích hợp.
- `redacted`: giữ nội dung nhưng thay giá trị bí mật bằng `<REDACTED>`.
- `binary`: sao chép nguyên (ảnh/pdf/zip), không quét nội dung.
- `dedup`: trùng nội dung, bỏ bớt.
- `pending_patch_to_lacia_memory`: 2 file code memory, được vá và đưa vào `lacia/memory/`.

## Loại trừ (không đưa vào repo)

| Lý do | Số file |
|---|---|
| snapshot_or_user_backup | 76 |
| auto_push_or_restore_script | 9 |
| extension_.db | 2 |
| cron_dir | 1 |

Toàn bộ danh sách: `exclusions.json` (để bên cạnh).

## Đính chính manifest

Có 297 dòng manifest trùng path (cùng sha256), do một số skill gói sẵn
bộ kỹ năng con trong nội dung; trên đĩa chỉ có một bản. CSV đã dedupe theo path.

## Bị loại sau khi review

`source-archive/lacia-core-backup/config.yaml` (runtime config gốc) đã bị loại ở commit follow-up
theo §6. Sau loại trừ này: 1.235 file duy nhất, 89 lý do loại trừ. Xem `PRIVACY_AND_SECRETS.md`.
