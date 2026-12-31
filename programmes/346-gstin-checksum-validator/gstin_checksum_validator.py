"""346 GSTIN Checksum Validator.

Validates a GSTIN's structure (state code, PAN pattern, entity code, 'Z') and its mod-36 checksum character.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
import re
CHARS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
def gstin_check_char(first14):
    total, factor = 0, 1
    for c in first14:
        p = CHARS.index(c) * factor
        total += p // 36 + p % 36
        factor = 2 if factor == 1 else 1
    return CHARS[(36 - total % 36) % 36]
def validate_gstin(gstin):
    g = str(gstin).strip().upper()
    pattern_ok = bool(re.fullmatch(r"[0-9]{2}[A-Z]{5}[0-9]{4}[A-Z][1-9A-Z]Z[0-9A-Z]", g))
    checksum_ok = pattern_ok and gstin_check_char(g[:14]) == g[14]
    return {"gstin": g, "pattern_ok": pattern_ok, "checksum_ok": checksum_ok,
            "valid": pattern_ok and checksum_ok, "state_code": g[:2] if pattern_ok else None}
