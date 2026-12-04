---
name: casino-app-analysis
title: Casino / Gambling App APK Analysis
category: software-development
description: "Reverse-engineer Vietnamese online gambling APK files (Cocos2D/Cocos Creator) — extract config, find encryption keys, analyze protocol, and build data tools. Covers PG Slot, BY88, and similar platforms."
triggers:
  - user provides an APK for analysis (BY88, PG Slot)
  - user provides a casino/gambling web URL (canohu.to, vuabet)
  - reverse engineer a casino/gambling app (APK or web)
  - find API endpoints or game data from APK or web JS bundles
  - extract encryption keys from native .so libraries
  - decrypt Lua bytecode
  - analyze Cocos Creator Web game bundles (bundle.am*.js, JSZip)
  - discover hidden API servers behind casino CDN domains
categories: ["software-development"]
tags: [apk, reverse-engineering, gambling, casino, cocos2d, xxtea, android]
related_skills: ["browser-automation-scraping"]
---

# Casino / Gambling App APK Analysis

## Quick Triage (First 5 Minutes)

1. **Check config.txt** → `cat assets/res/config.txt` — if HTTP config URL found, fetch it immediately
2. **Check web version** → navigate to the app's domain in browser. Landing page with download buttons = NO game. Real Cocos Creator canvas = YES
3. **Check native libs** → `find lib/ -name "*.so"`. If only `libcocos2dlua.so` = Cocos2D game (likely encrypted Lua). If `libclinkapi-lib.so` = custom TCP protocol
4. **Decision**: WebView wrapper → easy (HTTP APIs). Cocos2D encrypted Lua + TCP → hard (needs Android device for runtime hook)

## Resource Constraints

- **Android emulator on x86_64 host**: Can't run ARM native libs without translation layer. Even with libndk_translation, Cocos2D games may crash or be too slow.
- **/tmp space**: System images need >3GB free in /tmp during extraction.
- **No Android device = dead end** for Cocos2D encrypted Lua games. The XXTEA key is generated at runtime in Lua — cannot crack statically.
- **User patience**: If initial probes fail (config 403, web=landing, Lua encrypted), pivot quickly. Don't deep-reverse without a runtime capture path.
- **System check before heavy work**: `free -h` before large extractions or Docker. RAM/CPU > 80% → warn. Docker + sqlmap + gobuster + browser simultaneously = crash.

[... continued content of SKILL.md ...]
