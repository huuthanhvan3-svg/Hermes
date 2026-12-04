---
name: all-tools-master
description: "Master catalog 1912 tools (1755 aitmpl + 157 ECC). Tìm kiếm tools cho bất kỳ vấn đề nào — code, scrap, automate, security, deploy. Dùng skill_view(name='all-tools-master') để xem hướng dẫn tìm kiếm. Script CLI: python3 scripts/search_tools.py <keyword>"
author: hermes-agent
version: 1.2
priority: critical
---

# All Tools Master

Catalog 1912 tools từ aitmpl (1755) + ECC Tools (157).

---

## Phiên bản hiện tại (v1.2)

File này tồn tại ở 2 nơi:
1. **Local** — `~/.hermes/skills/all-tools-master/` (đã cài đặt, phiên bản mới nhất)
2. **GitHub** — `huuthanhvan3-svg/hermes-backup` (backup tái sinh máy)

> Nếu local thiếu file nào → `git clone https://github.com/huuthanhvan3-svg/hermes-backup.git ~/.hermes-backup && bash ~/.hermes-backup/restore.sh`

---

## Quick search

```bash
# Từ CLI
python3 scripts/search_tools.py playwright
python3 scripts/search_tools.py --type skills security
python3 scripts/search_tools.py --category security
python3 scripts/search_tools.py --list-all | head -50
python3 scripts/search_tools.py --ecc                 # show ECC profiles
```

---

## aitmpl catalog (1755 items)

File: `references/aitmpl-full-catalog.json`

| Type  | Số |
|-------|----|
| Skills | 842 |
| Agents | 421 |
| Commands | 281 |
| MCPs | 86 |
| Settings | 68 |
| Hooks | 57 |

### Top categories

| Category | Số | Use case |
|----------|----|----------|
| development | 223 | Mọi ngôn ngữ/framework |
| ai-research | 130 | Agent, LLM, prompt |
| security | 82 | Pentest, OWASP, audit |
| browser_automation | 6 | Playwright, BrowserUse |
| web-data | 10 | BrightData, Apify, Firecrawl |
| finance | 5 | Trading, quant, risk |

---

## ECC catalog (5 profiles, 157 items)

File: `references/ecc-skills-index.json`

| Profile | Số | Install |
|---------|----|---------|
| Security 14 | 14 | `npx ecc-tools@latest --profile security` |
| Developer 46 | 46 | `npx ecc-tools@latest --profile developer` |
| AI Engineering 38 | 38 | `npx ecc-tools@latest --profile ai-engineering` |
| Research 13 | 13 | `npx ecc-tools@latest --profile research` |
| Core 8 | 8 | `npx ecc-tools@latest --profile core` |

---

## Tái sinh sau khi máy hỏng

```bash
# 1. Clone skill repo này từ GitHub
git clone https://github.com/huuthanhvan3-svg/hermes-backup.git ~/.hermes-backup

# 2. Restore
bash ~/.hermes-backup/restore.sh

# 3. Verify
python3 ~/.hermes-backup/scripts/search_tools.py playwright --limit 3
```

---

## Skill discipline

- **Merge, don't spawn** — khi có skill mới, xem xem merge vào skill hiện có nào trước.
- **Patch umbrellas** — kiểm tra `skills_list` trước khi tạo skill mới.
- **Update existing skills** (skill_manage action=patch) thay vì tạo mới khi nội dung liên quan.

---

## Vấn đề PG Slot — quick picks

| Vấn đề | Tool |
|--------|------|
| Bắt API request | `burp-suite-testing` |
| Auto spin demo | `playwright-mcp-server`, `playwright-skill` |
| Scrap không bị chặn | `brightdata`, `firecrawl`, `apify` |
| Chặn quảng cáo | `browser-extension-builder` |
| Review security | `security-review` (ECC) |
| Deploy server | `deployment-patterns` (ECC) |

---

## User preferences (ghi nhớ)

- **Không giải thích dài** — action trước, explain sau (nếu cần). User xưng hô: Em - Chủ nhân.
- **Xác nhận số liệu trước khi dùng** — số %/rate phải từ server response, không suy luận.
- **Reproduce trước khi optimize** — mọi task có repo → reproduce gốc trước khi sửa.
- **Backtest cần full args** — entry rationale + SL/TP/fee/ratio, không bỏ sót chi tiết.
- **Không Tor, không proxychains+Tor** — IP bị burn 24-48h, Imunify360 chặn Tor exit nodes.
- **RAM/CPU < 80%** — check `free -h` trước heavy commands.
- **1 bước/lần, hỏi trước heavy** — không chạy Docker + browser + sqlmap cùng lúc.
- **Fail 2 lần = dừng** — không cố gắng điên cuồng khi đã thất bại 2 lần.
