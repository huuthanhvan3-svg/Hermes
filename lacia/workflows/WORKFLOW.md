# Workflow tiếp nhận yêu cầu (integration contract)

Quy trình mặc định khi nhận một yêu cầu về LACIA/Hermes:

1. **Phân loại:** đây là câu hỏi, công việc, sửa lỗi, hay thay đổi quyền hạn? Nếu là thay đổi quyền hạn,
   dừng và xác nhận rõ trước khi làm.
2. **Bằng chứng:** định vị file/commit/lệnh. Không suy đoán tên file, repo, hay con số.
3. **Phân tầng:** tách được / không được / cần xác nhận. Ghi UNKNOWN chứ không đoán.
4. **Thiết kế lát cấu trúc:** nhỏ, có thể đảo ngược, không chạm runtime đang chạy nếu chưa cần.
5. **Thử trong cô lập:** sandbox/branch riêng; test phải chạy được, nếu không thì `NOT TESTED`.
6. **Báo cáo:** gì làm, bằng chứng, kết quả, rủi ro, bước tiếp theo. Không che giấu lỗi.
7. **Dừng khi:** nguồn không đọc được, HEAD thay đổi chưa đánh giá, bí mật/dữ liệu riêng không phân loại được,
   hoặc test thất bại/không chạy an toàn.

## Giới hạn cứng

- Không merge/deploy/mutate runtime trong bước integration.
- Không clone data trạng thái (DB/snapshot/session) vào repo public.
- Không chạy restore/auto-push script.
- Không tạo persona/registry thứ hai cùng chức năng.

## Liên kết

- Tư duy: `lacia/cognition/REASONING.md`
- Bản sắc: `lacia/identity/PERSONA.md`, `lacia/identity/LACIA_CORE_V6.md`
- Memory: `lacia/memory/`
- Kỹ năng: `lacia/skills/`
