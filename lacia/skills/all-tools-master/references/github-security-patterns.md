---
name: github-security-review
description: "Security patterns cho GitHub: private backup repos, token handling, git-credential integration. Dùng khi tạo/cấu hình repo backup, đổi visibility, hoặc xử lý GitHub token từ CLI."
---

# GitHub Security Patterns

## Repo visibility

- **Backup repos mặc định PRIVATE** — không bao giờ để backup công khai, kể cả nếu catalog không có secret.
- Đổi GitHub visibility qua API: `PATCH /repos/:owner/:repo` với `{"private": true}`.
- Không check "Initialize this repository" khi tạo mới — muốn push code đã có sẵn.

## Token retrieval non-interactively

```python
import subprocess
result = subprocess.run(
    ["git", "credential", "fill"],
    input=b"protocol=https\nhost=github.com\nusername=<USERNAME>\n",
    capture_output=True
)
token = next(line[9:] for line in result.stdout.decode().split("\n") if line.startswith("password="))
```

`git credential fill` đọc từ `~/.git-credentials` hoặc credential store — không hardcode token.

## Tạo repo qua GitHub API

```python
import urllib.request, json
data = json.dumps({"name": "repo-name", "public": False, "auto_init": False}).encode()
req = urllib.request.Request(
    "https://api.github.com/user/repos",
    data=data,
    headers={"Authorization": f"token {token}", "User-Agent": "hermes-agent"},
    method="POST"
)
```

## Backup pattern

1. Build backup locally (`/tmp/hermes-backup-repo`)
2. Tạo GitHub repo (private) qua API
3. `git push -u origin main`
4. Tái sinh: `git clone → restore.sh`

## Checklist trước khi push backup

- [ ] Repo là private, không public
- [ ] Không có file `.env`, `config.yaml`, token, key
- [ ] Confirm `.gitignore` bao gồm `*.key`, `*.pem`, `.env`
- [ ] `git credential fill` lấy token, không hardcode
- [ ] Xác nhận branch là `main` không `master` (GitHub default 2024)
