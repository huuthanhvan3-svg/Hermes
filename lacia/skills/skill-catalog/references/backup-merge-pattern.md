# Backup Merge Pattern — Skill Inventory & SOUL+BOD Generation

## Tổng quan

Khi có nhiều bản backup Hermes (ví dụ: `hermes-backup`, `lacia-core-backup`) cần merge,
workflow này scan disk thực tế để inventory, merge catalog JSON, và tạo document hợp nhất.

---

## Bước 1: Clone tất cả backup về

```bash
git clone https://github.com/.../repo1.git /path/to/backup-1
git clone https://github.com/.../repo2.git /path/to/backup-2
```

## Bước 2: Đếm SKILL.md thực tế trên mỗi backup

```bash
# Mỗi backup
find /path/to/backup-*/skills -name 'SKILL.md' | wc -l
ls /path/to/backup-*/skills/ | sort
```

## Bước 3: Merge into ~/.hermes/skills/

```bash
# Copy/rsync từ backup vào skill chính
rsync -a --delete /path/to/backup-*/skills/ ~/.hermes/skills/
```

## Bước 4: Đọc frontmatter từ tất cả SKILL.md

```bash
python3 -c "
import glob, re
for f in sorted(glob.glob('~/.hermes/skills/*/SKILL.md')):
    with open(f) as fh: raw = fh.read()
    fm = re.search(r'^---\\n(.*?)\\n---', raw, re.DOTALL)
    # ... parse yaml
"
```

## Bước 5: Gom nhóm class-level

Sắp xếp skill vào các class sau:

| Class | Gợi ý số lượng |
|---|---|
| Công cụ & phát triển | 8-12 |
| Kiến trúc & thiết kế | 5-7 |
| Quy trình & quản lý | 5-7 |
| Bảo mật & vận hành | 4-6 |
| Nghiên cứu & phân tích | 2-4 |
| Tự chỉnh & tối ưu | 3-5 |
| Ghi chú & tri thức | 4-6 |
| Agent tự chủ | 2-4 |
| Cộng đồng | 2-3 |

Không có class "Other" — nếu không rõ, hãy đặt vào class gần nhất.

## Bước 6: Xây dựng SOUL+BOD merged

File đầu ra: `~/.hermes/SOUL_AND_BOD_MERGED.md`

Cấu trúc:
- **Soul**: tính cách, model, nguyên tắc sống còn, chính sách
- **Bod**: skill table theo nhóm class-level
- **Stats**: đếm nguồn, SKILL.md count, sub/top-level
- **Directory structure**: cấu trúc thư mục skill chuẩn
- **Usage**: commands nhanh

## Bước 7: Zip deliverable

```bash
zip ~/LACIA_SOUL_AND_BOD.zip ~/.hermes/SOUL_AND_BOD_MERGED.md
```

## Bước 8: Verify

```bash
ls ~/.hermes/skills/*/SKILL.md | wc -l  # nên khớp số báo cáo
cat ~/.hermes/SOUL_AND_BOD_MERGED.md | head -50  # đọc thử
```

---

## Pitfall

- **Không tin catalog JSON đơn thuần**: luôn scan disk thực tế
- **Không thêm class "Other"**: mỗi skill phải thuộc 1 class rõ ràng
- **Không ghi đè config.yaml/state.db** trong quá trình merge
- **Không zip cache/ temp**: chỉ zip file hợp nhất và references
