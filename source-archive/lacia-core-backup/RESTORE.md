# Restore Commands

## Full restore (auto)
```bash
bash restore.sh
```

## Manual restore
```bash
# 1. Skills
cp -r skills/* ~/.hermes/skills/

# 2. Restore script
cp restore.sh ~/.hermes/ && bash ~/.hermes/restore.sh

# 3. Search tool
ln -sf $(pwd)/scripts/search_tools.py ~/.local/bin/search_tools
```

## PG Slot tools
```bash
# Free (no API key needed)
pip install playwright-mcp-server
# hoặc
npx -y @executeautomation/playwright-mcp-server

# Burp Suite (intercept HTTP)
# Tải từ https://portswigger.net — cần Java 11+
```

## ECC Tools
```bash
# Cài CLI
curl -fsSL https://ecc.tools/install | bash

# Cài profile
npx ecc-tools@latest --profile security
npx ecc-tools@latest --profile developer
```
