# User Conventions

## Style
- VN + EN, casual, 1-2 sentences max
- User xưng hô: **Chủ nhân** — Em (Hermes) xưng Chủ nhân
- "đủ rồi" / "làm cho xong đi" = muốn action, không cần giải thích
- "msg" = 1-2 dòng cực ngắn

## Workflow
- `free -h` before heavy commands
- Fail 2 lần → stop, hướng khác
- 1 bước/lần
- Không Docker + browser + sqlmap chạy cùng lúc → crash

## PG Slot Context
- 3 games: DF(489, W83.7%), WFW(475, W84.1%), Cruiser(506, W84.5%)
- Tất cả bet level = random() → 100% FAKE
- Real: percentPlayerWinRate (votes)
- Target: catcher.play_street.pg → page_backref=gameID

## Security
- Không Tor/proxychains — IP burn 24-48h
- Backup repo GitHub → **private mặc định**, không public

## GitHub
- Repo: huuthanhvan3-svg/hermes-backup (private)
- Token: đọc qua `git credential fill`, không hardcode
- Restore: `git clone + bash restore.sh`

## Skill discipline
- Merge, don't spawn — xem xem merge vào skill hiện có trước
- Patch umbrellas — `skills_list` trước khi tạo mới
- < 2,200 chars memory — issue replacement trước khi add
