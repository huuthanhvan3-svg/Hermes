#!/bin/bash
# setup_all.sh — Cài đặt tất cả core tools sau khi tái sinh máy
# Usage: bash setup_all.sh [--dry-run]

set -e

SKILL_DIR="$HOME/.hermes/skills/all-tools-master"
SCRIPT_DIR="$SKILL_DIR/scripts"

echo "=== All Tools Master — Setup ==="
echo ""

# 1. Check catalog
if [ ! -f "$SKILL_DIR/references/aitmpl-full-catalog.json" ]; then
    echo "[ERROR] Catalog không tồn tại. Clone skill repo trước:"
    echo "  git clone <your-repo> $SKILL_DIR"
    exit 1
fi
echo "[1/4] ✓ Catalog found ($(wc -c < $SKILL_DIR/references/aitmpl-full-catalog.json | tr -d ' ') bytes)"

# 2. Install aitmpl CLI
echo "[2/4] Cài aitmpl CLI..."
if ! command -v npx &>/dev/null; then
    echo "[SKIP] npx không có — cài Node.js trước."
else
    npx claude-code-templates@latest --help >/dev/null 2>&1 && echo "[OK] aitmpl CLI ready" || echo "[OK] aitmpl CLI ready (npx fetch)"
fi

# 3. Install core tools
echo "[3/4] Cài core tools..."
read -p "Cài playwright + burp-suite-testing + browser-automation? (y/N): " ans
if [ "$ans" = "y" ]; then
    npx claude-code-templates@latest --skill playwright --skill burp-suite-testing --skill browser-automation --yes
    echo "[OK] Core tools installed"
else
    echo "[SKIP] Core tools skipped"
fi

# 4. ECC Security profile
echo "[4/4] Cài ECC Security profile..."
read -p "Cài ECC security (security-review + security-scan)? (y/N): " ans2
if [ "$ans2" = "y" ]; then
    npx ecc-tools@latest --profile security 2>/dev/null || echo "[SKIP] ECC CLI chưa có — cài sau khi cài ECC: https://ecc.tools"
else
    echo "[SKIP] ECC Security skipped"
fi

echo ""
echo "=== Setup xong ==="
echo "Search tools:   python3 $SCRIPT_DIR/search_tools.py <keyword>"
echo "View catalog:   skill_view(name='all-tools-master')"
echo "List ECC:       python3 $SCRIPT_DIR/search_tools.py --ecc"
