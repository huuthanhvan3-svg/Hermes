# Session Rules — User Enforced (2026-05-18 session)

## Operator Constraints

1. **VERBOSITY VETO**: When user says "msg" or "rút gọn ngay", respond 1-2 lines ONLY. No explanation.
2. **FABRICATED DATA VETO**: "NGHIÊM CẤM bịa số liệu." Any %/rate/bet not from server response → drop.
3. **"Từ đầu"** = start fresh, no assumed prior context.
4. **"Hỏi trước heavy commands"**: ASK with `clarify()` before any install/deploy/git clone/npm install/large extraction.
5. **"1 bước/lần"**: Report result after each step. Wait for go-ahead.
6. **Fail-2x-Stop Rule**: If wall hit 2x with different approaches, STOP, report what's NOT working, ask user for direction. 1-3 lines + 2-3 options.
7. **Resource limits**: `free -h` before heavy commands. RAM/CPU > 80% → warn.
8. **Tor VETO (ABSOLUTE)**: Any Tor/Onion/proxychains routing = gone. IP burns 24-48h.
9. **"Ngắn / ít giải thích" → 1-2 line response.**
