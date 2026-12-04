# Test report — integration branch

Chạy trên: Linux (parrot), Python 3.13.5, workspace cô lập. Không sửa runtime Hermes.

## Kết quả tóm tắt

| # | Kiểm tra | Kết quả |
|---|---|---|
| 1 | `py_compile` toàn bộ `.py` trong cây | PASS (99 file) |
| 2 | Import `lacia_memory` + `lacia_evolution` trong HOME rỗng | PASS, 0 file được tạo |
| 3 | Không side-effect import (không `os.makedirs` cấp module) | PASS (đã vá) |
| 4 | Không còn `subprocess`/git push trong module memory | PASS (chỉ còn comment policy) |
| 5 | Secret scan strict trên toàn cây | PASS, 0 hit |
| 6 | Không có `*.db`, `*.sqlite`, `snapshots/**`, `user_backup/**`, `.env`, restore/auto-push script | PASS |
| 7 | `config.example.yaml`: 367/367 key, không credential/URL/path | PASS |
| 8 | Độ phủ nguồn: 2.166 file → 1.236 path duy nhất + loại trừ | PASS (xem dưới) |
| 9 | `main` không bị thay đổi | PASS (xem mục F) |
| 10 | Unit test behavior của nguồn | NOT TESTED |
| 11 | Cài vào `~/.hermes` thật và chạy end-to-end | NOT TESTED (ngoài phạm vi, chưa duyệt) |

## Chi tiết

### 1. Syntax
```
find <tree> -name '*.py' -print0 | xargs -0 -n1 python3 -m py_compile
rc=0, 99 file
```

### 2. Import isolation
```
TMP=$(mktemp -d); cp lacia/memory/*.py "$TMP"; cd "$TMP"
HOME="$TMP" PYTHONDONTWRITEBYTECODE=1 python3 -c "import lacia_memory, lacia_evolution"
find "$TMP" -mindepth 1
```
Kết quả: import ok; `find` chỉ còn đúng 2 file `.py` đã copy, không có file/directory mới.
(Hai mục là chính hai file source, không phải side-effect.)

Gốc lỗi đã vá:
- `lacia_memory.py`: bỏ 2 `os.makedirs` cấp module; thêm `_ensure_dirs()` gọi trong `get_conn()`.
- `lacia_evolution.py`: bỏ `os.makedirs(LOG_DIR)` cấp module; tạo thư mục trong `log_engine`,
  `save_checked_sessions`, và nơi ghi `last_hash_file`.

### 3. Auto-push
```
grep -nE "subprocess|git push|os.system" lacia/memory/*.py
```
Chỉ còn comment policy. Block copy DB + `git add/commit/push` vào `~/lacia-core-backup` đã bị thay.

### 4. Secret scan
Pattern: AWS, GitHub, Slack, Google API, Bearer, OpenAI (`sk-` có ranh giới từ), PEM private key,
assignment generic. Kết quả: 0 hit sau redaction. 19 vị trí đã được thay `<REDACTED>`
(xem `docs/integration/redactions.json`).

Lưu ý: giá trị enum trong `config.example.yaml` (`auto`, `local`, `default`, `verbose`) là giá trị schema,
không phải bí mật; mọi URL/path/token/secret đều là `<value>`/`<REDACTED>`.

### 5. Loại trừ
- 76 file `snapshots/**` / `user_backup/**` (gồm nhiều `state.db` ~60 MB).
- 9 file restore/auto-push (`restore.sh`, `restore_all.sh`, `hermes_backup.sh`, `hermes_backup_manager.py`, kể cả một bản trong skill).
- 2 file `*.db`.
- 1 file `cron/**`.
Kiểm tra lại trên cây đích: 0 kết quả khớp.

### 6. Độ phủ
- Tổng file nguồn: 2.166.
- Path duy nhất trong cây tích hợp: 1.235 (sau khi loại config.yaml runtime ở commit follow-up).
- Loại trừ: 89; canonical/pending: 89 (trong đó có phần đã copy).
- 232 kỹ năng chuẩn; 232 `SKILL.md`; 43 file references (gồm README).
- 29 file `source-archive/` (docs/catalogs/scripts còn lại).

Lưu ý manifest: 1.533 thao tác ghi nhưng 1.236 path duy nhất trong manifest (1 file bị loại
sau review → 1.235 trên cây); 297 trùng là bản lồng trong nội dung skill ghi hai lần với cùng sha256.

### 7. Config example
- Đọc schema `config.yaml` nguồn (367 leaf), sinh lại cấu trúc, thay mọi giá trị chuỗi bằng `<value>`,
  secret-like key bằng `<REDACTED>`.
- Kiểm tra ngược: không còn URL, đường dẫn `/home/`, `sk-`, `ghp_`, `Bearer`, `AKIA`, `AIza`.
- Không copy `config.yaml` runtime.

## Chưa test (không được coi là PASS)

- Test unit/integration đầy đủ của ba nguồn (không có suite tương ứng được chạy trong việc này).
- Hành vi runtime của Hermes với bộ skills/persona này (chưa cài, chưa duyệt).
- Tương thích ngược với phiên bản Hermes cũ.
- Hiệu năng/memory của `lacia_memory.py` với dữ liệu thật (không có DB).

Kết luận: **sẵn sàng để review/merge nháp**, không phải "đã tích hợp runtime".
