#!/usr/bin/env python3
"""XXTEA decryption for Cocos2D-x encrypted .luac files.

Usage: python xxtea_decrypt.py <encrypted.luac> <key> [output.luac]

If key is omitted, tries common Cocos2D defaults.
If output.luac is omitted, writes to decrypted_<name>.luac
"""
import struct, sys, os

DELTA = 0x9E3779B9

def xxtea_decrypt(data: bytes, key: bytes) -> bytes:
    """Standard XXTEA decryption (Cocos2D-x compatible)."""
    if not data or not key:
        return b''
    if isinstance(key, str):
        key = key.encode('ascii')

    n = max(1, (len(data) + 3) // 4)
    v = []
    for i in range(n):
        if i * 4 + 4 <= len(data):
            v.append(struct.unpack('<I', data[i*4:i*4+4])[0])
        else:
            pad = len(data) - i*4
            chunk = data[i*4:] + b'\x00' * (4 - pad)
            v.append(struct.unpack('<I', chunk)[0])

    k = []
    for i in range(4):
        if i * 4 + 4 <= len(key):
            k.append(struct.unpack('<I', key[i*4:i*4+4])[0])
        else:
            k.append(0)

    rounds = 6 + 52 // n
    sum_val = (rounds * DELTA) & 0xFFFFFFFF

    while sum_val != 0:
        e = (sum_val >> 2) & 3
        for p in range(n - 1, 0, -1):
            v[p] = (v[p] - (
                ((v[p-1] >> 5) ^ (v[(p+1) % n] << 2)) +
                ((v[(p+1) % n] >> 3) ^ (v[p-1] << 4)) ^
                (sum_val ^ v[(p-1+e) % n]) ^
                (k[(p & 3) ^ e] ^ v[p-1])
            )) & 0xFFFFFFFF
        v[0] = (v[0] - (
            ((v[n-1] >> 5) ^ (v[1] << 2)) +
            ((v[1] >> 3) ^ (v[n-1] << 4)) ^
            (sum_val ^ v[(n-1+e) % n]) ^
            (k[0] ^ v[n-1])
        )) & 0xFFFFFFFF
        sum_val = (sum_val - DELTA) & 0xFFFFFFFF

    result = b''
    for w in v:
        result += struct.pack('<I', w)

    # Trim padding
    null_pos = result.find(b'\x00')
    if null_pos > 0:
        return result[:null_pos]
    return result


def make_code_xor(s: str) -> bytes:
    """Simulate SystemPlatform.makeCode() XOR transform.
    
    XORs each byte with (index mod 8) + 1
    """
    result = bytearray()
    for i, c in enumerate(s.encode() if isinstance(s, str) else s):
        xor_val = (i % 8) + 1
        result.append(c ^ xor_val)
    return bytes(result)


def find_header(data: bytes) -> tuple[int, bytes]:
    """Find and strip custom Cocos2D-x header.
    
    Returns (header_size, payload) — if no known header found,
    header_size=0 and payload=data.
    """
    known_headers = [
        b'plc284nnwoyslt48dfolk',  # BY88
    ]
    for h in known_headers:
        if data[:len(h)] == h:
            return len(h), data[len(h):]
    # Try generic: first 26 bytes that are printable ASCII
    if all(32 <= b <= 126 for b in data[:26]):
        return 26, data[26:]
    return 0, data


DEFAULT_KEYS = [
    b"2dxLua",           # Common Cocos2D-x default
    b"cocos2dxxtea",     # Another common default
    b"BY88_SECRET",
]


def main():
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <encrypted.luac> [key] [output]")
        sys.exit(1)

    path = sys.argv[1]
    with open(path, 'rb') as f:
        data = f.read()

    header_size, payload = find_header(data)
    print(f"  File: {path} ({len(data)} bytes)")
    print(f"  Header: {data[:header_size]} ({header_size} bytes)")
    print(f"  Payload: {len(payload)} bytes")

    keys_to_try = []
    if len(sys.argv) >= 3:
        key_str = sys.argv[2]
        keys_to_try.append(('direct', key_str, key_str.encode()))
        keys_to_try.append(('xored', key_str, make_code_xor(key_str)))
    else:
        for k in DEFAULT_KEYS:
            keys_to_try.append(('direct', k, k))
        # Also try the header itself
        if header_size > 0:
            hdr = data[:header_size]
            keys_to_try.append(('header-direct', hdr, hdr))
            keys_to_try.append(('header-xored', hdr, make_code_xor(hdr.decode('latin-1'))))

    for method, label, key in keys_to_try:
        result = xxtea_decrypt(payload, key)
        if not result or len(result) < 8:
            continue
        text = result[:100].decode('latin-1', errors='replace')
        readable = sum(1 for c in text if c.isprintable())
        if readable > 60:
            print(f"\n  ✓ KEY {method}/{label}: {len(result)} bytes, {readable}% readable")
            out_path = sys.argv[3] if len(sys.argv) >= 4 else f"decrypted_{os.path.basename(path)}"
            with open(out_path, 'wb') as f:
                f.write(result)
            print(f"  Saved to {out_path}")
            return
        else:
            print(f"  ✗ Key {method}/{label}: only {readable}% readable")
    
    print("\n  No valid key found.")


if __name__ == '__main__':
    main()
