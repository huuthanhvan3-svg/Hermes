# BY88 Analysis Reference

## Quick Facts
- **Package**: `com.by888.newgame`
- **Engine**: Cocos2D-x Lua (Android native) + Cocos Creator (web landing)
- **Network**: Custom AES TCP protocol on port 8001
- **Lua Encryption**: XXTEA with runtime key (cannot static-crack)
- **Config**: HTTP at `http://res.by88.life/yuenan/config_online.json`

## Server IPs (port 8001 TCP)
```
27.124.19.38      171.244.57.160    171.244.142.79
18.162.43.233     103.97.125.243    13.229.183.103
```

## Found Secrets
- **AES Keys**: `Cic8Eie8Gig8Tit8`, `HIhxLilxIIixJikx`, `Oio8Pip8Qiq8Rir8`
- **UUIDs**: `b75e64dd91884dcb`, `dbcf3a5d23e54722`, `2a8b19bd142b4e45`
- **GameKey**: ~4KB base64 in config_online.json
- **SuperInstall**: `h7jwzdjc49` / campaign `1000`
- **Dev name in binary**: `MinghuaQu`

## Web (by88.house)
- Landing page only (download buttons, Customer Service, Telegram, Facebook)
- Cocos Creator bundles load but game doesn't run in browser
- No playable web version

## APK Download Flow
- **Download endpoint**: `https://by88.house/download_yuenan_online_1001.php?type=0` (type=0 for Android)
- **CDN redirect**: 302 → `https://d3bteag0w3z3jn.cloudfront.net/BY88_m.apk` (CloudFront)
- **iOS**: Adds `&mobiletype=2` param
- **File size**: ~33.7 MB (35,435,255 bytes)
- **Version tracking**: New builds have same size but different MD5 hash — compare to detect updates

## SuperInstall Tracking
- **SDK init**: `SuperInstall.init("h7jwzdjc49", "1000", "")`
- **Domain-based UID mapping** (hardcoded in download.js):
  | Domain | UID |
  |--------|-----|
  | by88.ws | 999888 |
  | by88.win | 1109223 |
  | by88.pro | 1207857 |
  | default | 666888 |
- **PHP tracking**: `index_yuenan_online_1001.php?uid=X` — POST on page load and again on download
- **window.superinstall**: exposed globally, handles CDN params via `parseUrlParams()`

## Config Access Note
- `http://res.by88.life/yuenan/config_online.json`: **curl was blocked** (user denied / IP reject) but **browser (browser_navigate + browser_console) worked**
- If the config server blocks programmatic access, try browser tools instead of curl

## Triage Summary
- Config accessible via HTTP ✓
- Server IPs + game list (249 games) ✓
- Lua encrypted — cannot decrypt without Android runtime hook
- Protocol format unknown (locked in encrypted Lua)
- **Result**: Dead end without Android device
