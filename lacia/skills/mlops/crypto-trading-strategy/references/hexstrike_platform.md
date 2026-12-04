# HexStrike AI — Pentesting Platform (Pre-installed)

## Discovery

Found pre-installed on Parrot OS via `dpkg -l | grep hexstrike`. Package: `hexstrike-ai`.

## Architecture

- **Server**: `/usr/share/hexstrike-ai/hexstrike_server.py` (17,289 lines, Flask, port 8888)
- **MCP Client**: `/usr/share/hexstrike-ai/hexstrike_mcp.py` (5,470 lines)
- **Binary**: `/usr/bin/hexstrike_server`, `/usr/bin/hexstrike_mcp`
- **Config**: `/usr/share/hexstrike-ai/hexstrike-ai-mcp.json`

## Key Capabilities

| Area | Tools Integrated |
|------|------------------|
| Web | nmap, gobuster, nuclei, nikto, sqlmap, ffuf, feroxbuster, katana, wpscan, burpsuite |
| Network | nmap-advanced, masscan, rustscan, autorecon, enum4linux, smbmap, hydra |
| API | arjun, paramspider, httpx, x8 |
| XSS | dalfox, jaeles |
| Bug Bounty | Recon pipeline, vulnerability hunting, business logic testing, OSINT, file upload testing |
| CTF | Challenge analysis, classification, solving, automation pipeline, team coordination |
| Payloads | Auto-generation with parameter optimization |
| Intelligence | AI-based target analysis, tool selection, attack chain creation, smart scan |

## Running

```bash
# Server
hexstrike_server --port 8888

# MCP Client (kết nối tới server)
hexstrike_mcp --server http://127.0.0.1:8888
```

## API Endpoints (30+)

- `/health` — system health + tool availability
- `/api/intelligence/analyze-target` — target profiling
- `/api/intelligence/select-tools` — AI tool selection  
- `/api/intelligence/smart-scan` — full scan pipeline
- `/api/intelligence/create-attack-chain` — attack chain generation
- `/api/bugbounty/reconnaissance-workflow` — automated recon
- `/api/ctf/analyze-challenge` — CTF challenge analysis
- `/api/payloads/generate` — payload generation
- `/api/command` — execute system commands
- `/api/processes/*` — process management (dashboard, list, status, terminate)

## Core Classes (40+)

- `IntelligentDecisionEngine` — Tool effectiveness per target type (web/network/api/cloud)
- `AIExploitGenerator` — Automated exploit generation
- `BugBountyWorkflowManager` — Bug bounty pipeline automation
- `CTFWorkflowManager` — CTF solving pipeline
- `TechnologyDetector` — CMS/framework/server detection
- `IntelligentErrorHandler` + `GracefulDegradation` + `FailureRecoverySystem` — Error handling
- `ParameterOptimizer` — Tool parameter optimization per target
- `RateLimitDetector` — WAF/rate limit detection

## Dependencies

- Python: flask, requests, aiohttp, beautifulsoup4, selenium, mitmproxy, psutil
- External: nmap, nuclei, gobuster, sqlmap (many may not be pre-installed)
