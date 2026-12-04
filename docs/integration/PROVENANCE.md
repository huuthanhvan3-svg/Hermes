# Provenance

## Nguồn và commit

| Repo | Commit | Trạng thái lúc bắt đầu |
|---|---|---|
| lacia-core-backup | `ccbcfbcec0883170e3012cf3ea9d018d2b88d56f` | UNCHANGED |
| lacia-memory | `7441af048bef5082ae6e8cd0f2a860ac5c7aebd9` | UNCHANGED |
| hermes-backup | `831f3dbced9d5bb2eecbb4e49a9c574820e9bbdd` | UNCHANGED |
| Hermes (target) main | `2d17ade93372ef9bc68a72c9657d480ffcfe123f528724487f4bdfd9846698f5` | main, rỗng |

## Quy trình

1. Kiểm tra HEAD bằng `git ls-remote` (không tin vào báo cáo cũ).
2. Clone vào workspace cô lập.
3. Dựng cây: skills chuẩn (232), references dedupe (42), phần còn lại → `source-archive/`.
4. Vá 2 file memory (side-effect + auto-push).
5. Test, secret scan, loại trừ kiểm tra.
6. Commit trên branch riêng, push, tạo Draft PR. Không đụng `main`.

## Giới hạn bằng chứng

- Báo cáo audit trước (1.904 path/2.166 occurrence, 260 trùng, 258 giống) **không** được dùng làm bằng chứng runtime.
  Số liệu này được tái kiểm tra trong lần build này (xem `MERGE_MANIFEST.md`).
- Không có test của nguồn được chạy đầy đủ; chỉ static/import/scan. Không tuyên bố PASS cho behavior.
