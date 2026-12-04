# LACIA — Integrated Knowledge & Runtime-Safe Repository

> **Trạng thái:** integration branch chờ review (Draft PR). **Chưa merge**, **chưa deploy**, **không thay đổi runtime Hermes đang chạy**.
>
> Repository này là **kho tri thức LACIA được hợp nhất có kiểm soát** từ ba nguồn Git, kèm lớp runtime tối thiểu
> (`lacia/`) và kho chứng minh tích hợp (`docs/integration/`). Nó không phải bản khôi phục snapshot cũ.

## 1. LACIA là gì

LACIA là một kiến trúc nhận thức cá nhân kéo dài (persistent personal cognitive architecture):
bản sắc/khung niềm tin, tư duy chiến lược, meta-cognition, học hỏi và bộ nhớ, kỹ năng làm việc,
và một quy trình tiếp nhận → phân tích → kiểm chứng → thực thi → báo cáo.

Nguyên tắc xuyên suốt: **bảo toàn tri thức, tích hợp hành vi, cô lập runtime**.
Tri thức được đưa vào; dữ liệu trạng thái cũ (SQLite, snapshot, session, user_backup) **không** được nhập.

## 2. Ba nguồn và target

| Nguồn | Commit được kiểm tra | Loại |
|---|---|---|
| `huuthanhvan3-svg/lacia-core-backup` | `ccbcfbcec0883170e3012cf3ea9d018d2b88d56f` | private, backup core + skills |
| `huuthanhvan3-svg/lacia-memory` | `7441af048bef5082ae6e8cd0f2a860ac5c7aebd9` | public, memory/evolution + references |
| `huuthanhvan3-svg/hermes-backup` | `831f3dbced9d5bb2eecbb4e49a9c574820e9bbdd` | private, skills + references |
| `huuthanhvan3-svg/Hermes` (target) | `2d17ade93372ef9bc68a72c9657d480ffcfe123f528724487f4bdfd9846698f5` (main, trống) | public |

HEAD của cả ba nguồn đã được xác nhận **không đổi** so với commit trên khi bắt đầu tích hợp.
Target là repo **public**, rỗng (chỉ có commit khởi tạo), tạo `2026-12-04T18:18:41Z`.

## 3. Cấu trúc

```
lacia/
  identity/       PERSONA.md (canonical v3.0.0), LACIA_CORE_V6.md (spec V6)
  cognition/      REASONING.md (trích §IV–§V của CORE V6, nguyên văn)
  memory/         lacia_memory.py, lacia_evolution.py (đã vá an toàn), SCHEMA.md, README.md
  skills/         232 kỹ năng chuẩn (một bản/một logical path) + SKILL_REGISTRY.json
  references/     references/book-notes/pentest-kb đã dedupe, có namespace theo nguồn
  workflows/      WORKFLOW.md (tiếp nhận → kiểm chứng → thực thi → báo cáo)
  integrations/hermes/   adapter notes
source-archive/   toàn bộ file còn lại (đã dọn, đã redact), kèm provenance
docs/integration/ manifest, conflicts, privacy/secrets, compatibility, test report, provenance
config.example.yaml   khung schema, KHÔNG chứa giá trị thật
```

Đường dẫn tự động nạp skill của Hermes chỉ nên trỏ tới `lacia/skills/`.
`source-archive/` là **nghĩa vụ trang trải (inert)** — không symlink/copy vào skills đang chạy.

## 4. Nguyên tắc đọc này repository

1. **Bằng chứng trước, kết luận sau.** Mỗi khẳng định về hành vi phải có file/commit/lệnh.
2. **Tách bạch:** bằng chứng (đo được) / suy luận (hợp lý) / chưa biết (UNKNOWN). Không chuyển UNKNOWN thành PASS.
3. **Không nạp trạng thái cũ.** Không mở `*.db`, `snapshots/**`, `user_backup/**`, session, log.
4. **Không tự ý nạp kỹ năng cạnh tranh.** Chỉ `lacia/skills/SKILL_REGISTRY.json` là danh sách chuẩn.
5. **Không ghi đè component Hermes đang chạy.** Branch này không sửa `~/.hermes`.

## 5. Ba chữ cái của việc hợp nhất

- **Preserve knowledge** — nội dung tri thức/bốn lớp (identity, cognition, skills, memory) được giữ nguồn gốc.
- **Integrate behavior** — mã memory được vá: không side-effect khi import, không tự `git push`, không tự ghi DB vào repo backup.
- **Isolate runtime** — dữ liệu trạng thái nằm ngoài repo; mọi thứ có thể ghi được đều là cấu hình/artifact của branch.

## 6. Trạng thái tích hợp

- Branch: `integration/lacia-full-2026-12-04`
- `main` **không** bị thay đổi.
- Đã chạy: syntax check, import-safety test, secret scan, phủ sóng file loại trừ.
- Chưa: merge, deploy, kích hoạt skill, sửa runtime.

Xem `docs/integration/TEST_REPORT.md` và `docs/integration/COMPATIBILITY.md`.

## 7. Ai làm việc với gì

- **PRINCIPAL (Dr. Stone):** quyết định giới hạn quyền, phê duyệt merge/deploy, là nguồn chân lý của mục tiêu.
- **CAPTAIN:** tiếp nhận báo cáo, kiểm chứng bằng chứng, quyết bước tiếp theo.
- **Specialist (QWEN/DEEPSEEK/ZAI/TAO/HERMES):** thực hiện một lát cấu trúc có giới hạn, trả về bằng chứng.

## 8. Giới hạn

- Integration này **không** phê duyệt triển khai runtime, **không** khôi phục database, **không** kích hoạt cron.
- Những file bị loại (snapshot, user data, restore/auto-push script) được liệt kê trong
  `docs/integration/PRIVACY_AND_SECRETS.md` với lý do — đây là lựa chọn an toàn, không phải mất mát im lặng.
- `lacia_memory.py`/`lacia_evolution.py` là bản vá tối thiểu; logic gốc giữ nguyên, chỉ thay hành vi nguy hiểm.
