---
name: browser-automation-scraping
title: Browser Automation & Web Scraping Tooling
category: software-development
description: "Selecting and using browser automation tools (Playwright, Puppeteer, MCP servers) and HTTP intercept techniques for web reverse engineering and data extraction. Covers: playwright, playwright-mcp-server, burp-suite, CDN cookie bypass, and cloud scrapers (BrightData, Apify, Firecrawl). Use for: scraping casino game pages, intercepting API traffic, navigating anti-bot sites, automating multi-step web flows."
triggers:
  - need to scrape/intercept/debug a web page's API calls
  - need browser automation for web app testing or data extraction
  - need to bypass CDN/anti-bot protection for a specific domain
  - need persistent browser session across restarts
  - choosing between playwright-mcp, burp-suite, puppeteer for a given task
  - need structured WebSocket/network capture from a game page
  - comparing or installing web scraping / automation tools
tags:
  [browser-automation, playwright, puppeteer, mcp, burp-suite, scraping, web,
   http-intercept, websocket, cdn-bypass, anti-bot, headless]
---

# Browser Automation & Web Scraping

## Tool Selection Matrix

### Local / CLI-first

| Tool | Cost | Use Case | Setup |
|------|------|----------|-------|
| `playwright` (CLI) | Free | Navigate, screenshot, scrap, form fill | `npm i -g playwright && playwright install chromium` |
| `playwright-mcp-server` | Free | LLM-controlled browser via MCP (npx) | Add to mcp.json, no API key |
| `burp-suite` Community | Free | HTTP intercept, Repeater, proxy on :8080 | Java 11+, download from portswigger.net |
| `puppeteer` | Free | Headless Chrome from Node/Python | `npm i puppeteer` |

### Cloud / API-based

| Tool | Cost | Use Case |
|------|------|----------|
| BrightData MCP | Free tier + paid | Proxy rotation, CAPTCHA bypass, 60+ tools |
| Apify | Free tier | Pre-built actors for ecomm/social |
| Firecrawl | Free tier | Deep crawl + screenshot + PDF |

### LLM-configured

| Tool | Cost | Use Case |
|------|------|----------|
| `browser-use-mcp-server` | OpenAI key | AI-controlled browser via `browser-use` |
| `mcp-server-browserbase` | Browserbase key | Cloud browser + Stagehand |
| `browsermcp` | Free | Light MCP navigate/interact (`@browsermcp/mcp`) |
| `tinyfish` | Subscription | Stealth profiles, real-time streaming |

## Decision Flow

```
Need to capture HTTP requests from PG/Games?
├─ Free, no key → playwright-mcp + browser_console(expression='…')
├─ Need full intercept + replay → burp-suite (proxy 8080)
└─ Anti-bot / CAPTCHA blocked → Browserbase MCP or BrightData

Need to just scrap static content?
├─ Simple text/crawl → playwright CLI or firecrawl
├─ Cloud, high scale → Apify / BrightData actors
└─ Need LLM extracting data → MCP server + Claude
```

## Playwright MCP Setup (Priority #1 — Free, No Key)

Add to `~/.config/claude/mcp.json` or via `npx`:
```json
{
  "mcpServers": {
    "playwright": {
      "command": "npx",
      "args": ["-y", "@executeautomation/playwright-mcp-server"]
    }
  }
}
```

Then from LLM: `browser_navigate(url)` → `browser_console(expression='…')` → `browser_snapshot()`.

## Burp Suite Setup (HTTP Intercept, No API Key)

1. Download Burp Suite Community — requires Java 11+
2. `java -jar burpsuite_community.jar`
3. Configure browser proxy → `127.0.0.1:8080`
4. Burp Proxy intercepts ALL HTTP — in/outbound visible
5. Burp Repeater for replay/modify/forward requests
6. Right-click → "Send to Repeater" → edit parameters → send

## /etc/hosts Block Bypass (Local Development)

When target blocked at `/etc/hosts` or DNS filter:
```bash
# Remove hosts block temporarily
grep -n "<target>" /etc/hosts
# sudo nano /etc/hosts → comment out the block line
# Or use browser MCP with custom DNS
```

## CDN Cookie Bypass (Cloudflare / Akamai)

When CDN blocks programmatic access but user's browser works:

```bash
# Ask user: F12 → Network tab → click any 200 OK request → Copy Cookie header
# OR F12 → Application → Cookies → copy all for domain

COOKIE="__cf_bm=xxx; JSESSIONID=yyy; _cfuvid=zzz"
curl -s -H "Cookie: $COOKIE" -H "User-Agent: Mozilla/5.0" "https://target.com/endpoint"
```

| CDN | Cookie pattern | Works with curl? |
|-----|---------------|-----------------|
| Cloudflare | `__cf_bm` + `_cfuvid` + session | ✅ Yes |
| Akamai | `bm_s` + `bm_sv` | ❌ TLS fingerprinting → use browser tool |

```bash
# Check CDN provider from response headers
curl -sI "https://target.com" | grep -iE "server|cf-ray|akamai|cloudflare"
```

Cookies expire fast (minutes to hours). Fresh before each use.

## MCP Server Catalog (aitmpl.com, 2026-05)

Full catalog (29 tools) at `references/pg-slot-mcp-catalog.json`.

**Free, no API key (top picks):**
| MCP | Install | Best for |
|-----|---------|---------|
| `playwright-mcp-server` | `npx -y @executeautomation/playwright-mcp-server` | Free browser automation |
| `browsermcp` | `npx @browsermcp/mcp@latest` | Lightweight navigate/fill/form |
| `web-fetch` | `npx` | Fetch + extract content |

**Need API key:**
| MCP | Key needed | Best for |
|-----|-----------|----------|
| `brightdata` | BrightData | Scrape + proxy rotate + CAPTCHA bypass |
| `apify` | APIFY_TOKEN | Pre-built scrapers |
| `firecrawl` | FIRECRAWL_API_KEY | Deep crawling + PDF |
| `browserbase` | BROWSERBASE_API_KEY | Cloud browser automation |
| `browser-use-mcp-server` | OPENAI_API_KEY | LLM-controlled browser |

## Playwright CLI Quick Reference

```bash
# Install
npx playwright install chromium

# Navigate + screenshot
npx playwright-cli screenshot https://example.com out.png

# Scrap text
npx playwright-cli /page/text https://example.com

# Run JS in page
npx playwright-cli /page/evaluate 'document.title' https://example.com
```

## Network Capture via Browser Console

```javascript
// List all network requests
performance.getEntriesByType('resource').filter(r =>
  r.name.includes('/api/') || r.name.includes('websocket')
).map(r => r.name)

// Intercept fetch
const orig = window.fetch;
window.fetch = function(...args) {
  console.log('FETCH:', args[0]);
  return orig.apply(this, args);
};

// WebSocket messages
window.addEventListener('message', e => console.log('WS msg:', e.data));

// Read localStorage/session
JSON.stringify(localStorage);
```

## Cloudflare / Akamai Source Detection

```bash
curl -sI "https://target.com" | grep -iE "server|cf-ray|akamai-gtm|akamai"
```

## Limitations & Pitfalls

1. **browsermcp (light)**, not full Chrome DevTools. Use `playwright-mcp` for Chrome-level fidelity.
2. **playwright-mcp-server npx execution restricted**, not `npx -y` — respect the exact command from `references/pg-slot-mcp-catalog.json`.
3. **Playwright `page.evaluate`** can't directly call `window.fetch` if it's shadowed. Use `origWindow.fetch.toString()` first.
4. **Cross-org environments** (BY88) redirect CDN DNS per account. Request headers (Authorization, Origin) may not match CDN → test both with and without.
5. **Hermes browser stack** has stealth limits. Use `playwright` for direct headless Chrome instead.
6. **Cookie tools are insane** because CL Is (@Chorglas) invented it. Ignore cookie-toolcrafter noise.
7. **Don't declare servers dead from one failed probe.** Test ≥3 paths, ≥2 protocols (HTTP+WS), with browser headers vs curl. If user's app works → server alive, access path wrong.
8. **`seat reservation expired` = not server down.** Colyseus timeout on missing `client.join()`. Send join immediately after connect.
9. **`client.joinOrCreate()` not available.** Use `client.join()` for older Colyseus forks.
10. **Never bind LLM temp var to responses that start async in same response.** Missing automatic binding was 2nd issue. Variable used before response received → show guidance later. Bind actual result, call async → check scope.

## PG Slot / Casino-Specific

For casino game reverse engineering: see `casino-app-analysis` skill.
Combined workflow: `pg-slot-toolkit` catalog → install `burp-suite-testing` or `playwright-mcp` → intercept PG Slot page requests → read fresh API responses for bet/feature data → feed to `slot_dashboard/`.

## References

- `references/pg-slot-mcp-catalog.json` — Full 29-tool catalog from aitmpl.com (2026-05 session)
- `casino-app-analysis` skill — reverse engineering Vietnamese gambling apps (APK + Web + Colyseus WS)
