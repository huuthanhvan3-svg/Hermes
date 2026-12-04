---
name: skill-catalog
description: "Tìm và chọn skill phù hợp từ toàn bộ hệ thống Hermes. Dùng khi có vấn đề cần giải quyết mà không biết dùng skill nào — search theo từ khóa, theo danh mục, hoặc browse tất cả. Liệt kê cả top-level và sub-skills, trả về chính xác path để gọi skill_view(). Ngoài ra, còn dùng khi cần audit, rebuild, merge hoặc inventory toàn bộ skill-system — scan thư mục thực tế, đọc SKILL.md frontmatter, gom nhóm chức năng, tạo SOUL+BOD merged docs, và zip deliverable."
---

## Khi nào dùng

- Có vấn đề cần giải quyết, chưa biết dùng skill nào
- Muốn tìm skill theo chức năng: "tạo diagram", "debug python", "deploy docker"
- Muốn xem tất cả skill trong 1 category
- Muốn biết có bao nhiêu skill, phân bổ như thế nào
- Đang rebuild / audit / merge toàn bộ hệ thống skill

---

## Cách dùng

### 1. Xem tổng quan catalog

Đọc file `~/skill-catalog.json` (hoặc `~/backup-skill-catalog.json` nếu đang merge) để xem toàn bộ skills với path và mô tả.

### 2. Search theo từ khóa

Tìm skill liên quan đến vấn đề:

```
search_skills("diagram")      → creative/architecture-diagram, excalidraw, drawio
search_skills("docker")       → devops/docker, cloud-browser-automation
search_skills("obsidian")     → obsidian-cli, obsidian-markdown, obsidian-bases, obsidian-vault
search_skills("github pr")    → github/github-pr-workflow, github-code-review
```

### 3. Scan thư mục LIVE (không phụ thuộc catalog JSON)

Khi cần inventory chính xác nhất, quét trực tiếp `~/.hermes/skills/`:

```python
import glob, os, re

HV = os.path.expanduser("~/.hermes/skills")

# Tất cả SKILL.md thực tế
skill_mds = sorted(glob.glob(f"{HV}/*/SKILL.md"))

# Đọc frontmatter YAML (name, description, source_repo...)
yaml_re = re.compile(r'^---\n(.*?)\n---', re.DOTALL)

results = []
for path in skill_mds:
    dir_name = path.split('/')[-2]
    with open(path) as f: raw = f.read()
    fm = yaml_re.search(raw)
    meta = {}
    if fm:
        for line in fm.group(1).split('\n'):
            if ':' in line and not line.startswith('-'):
                k, v = line.split(':', 1)
                meta[k.strip()] = v.strip().strip('"')
    results.append((dir_name,
                    meta.get('description', ''),
                    meta.get('source_repo', '')))

# In kết quả
for name, desc, src in results:
    print(f"{name:<45} | {src[:35]} | {desc[:60]}")
```

Đây là cách **đáng tin cậy nhất** khi:
- Mới merge 2 backup, không biết đâu là bản mới nhất
- Cần verify số lượng skill thực tế trên disk
- Catalog JSON bị lỗi hoặc chưa rebuild

### 4. Nhóm chức năng theo class-level

Sau khi scan, gom nhóm thành các class-level để inventory nhanh:

| Class | Kích hoạt | Use-case |
|---|---|---|
| `catalog` | Luôn | Tìm skill, phân loại, group theo chức năng |
| `audit` | rebuild | Xác nhận hoàn toàn, phát hiện thiếu/trùng |
| `merge` | sau restore | Hợp nhất nhiều source, tạo bản thể hợp nhất |
| `inventory` | thường xuyên | Xem mình có gì, kích hoạt cái nào, stats |

Khi quét xong, đưa ra phiên bản inventory đầy đủ:
1. **Table tất cả skill** có SKILL.md, kèm tên + mô tả + nguồn
2. **Table đếm nguồn**: addyosmani / mattpocock / hermes-custom
3. **Stats tổng hợp**: top-level vs sub-skill

### 5. Merge nhiều backup

```python
import json, os

# Đọc nhiều skill_catalog.json từ các backup
catalogs = {
  "current": json.load(open(os.path.expanduser("~/.hermes/skill-catalog.json"))),
  "lacia-backup": json.load(open(os.path.expanduser("~/.hermes/backup-skill-catalog.json"))),
}

# Merge: lấy superset, ghi nhận source
merged = {}
for src, cat in catalogs.items():
    for name, meta in cat.items():
        if name not in merged:
            merged[name] = {"paths": [], "sources": []}
        if meta.get("path") not in merged[name]["paths"]:
            merged[name]["paths"].append(meta["path"])
            merged[name]["sources"].append(src)

# Kết quả: mỗi skill có đủ paths và sources
```

Sau đó, **luôn xác nhận thực tế trên disk** bằng scan trực tiếp `~/.hermes/skills/` (section 3)

### 6. Xây dựng SOUL+BOD merged docs

Sau khi scan và group xong, tạo file hợp nhất gồm:
- **Soul section**: tính cách, model, nguyên tắc, cấu hình
- **Bod section**: tất cả skill theo nhóm class-level, mỗi skill có mô tả
- **Stats section**: đếm theo nguồn, nhóm, top-level/sub
- **Directory structure**: cấu trúc thư mục chuẩn
- **Usage section**: quick-start commands

Lưu file vào `~/.hermes/SOUL_AND_BOD_MERGED.md` rồi zip cho backup.

### 7. Verify

```bash
ls ~/.hermes/skills/*/SKILL.md | wc -l
ls ~/.hermes/skills | wc -l
cat ~/.hermes/SOUL_AND_BOD_MERGED.md | head -60
```

---

## Cấu trúc catalog JSON

```json
{
  "skill-name": {
    "path": "skill-name",
    "depth": 0,
    "type": "top-level",
    "parent": null,
    "description": "..."
  }
}
```

---

## Lưu ý

- Đừng dựa vào `skill-catalog.json` làm "sự thật duy nhất" — luôn scan disk để xác nhận
- Sub-skill không auto-load, cần `skill_view(path)` để load khi cần
- Khi merge nhiều nguồn, **ưu tiên disk-scan** thay vì JSON
- Run `build-skill-catalog.py` khi cài skill mới
