"""345 HSN Code Validator.

Validates HSN/SAC-style codes: numeric, 4/6/8 digits for goods (or 6-digit SAC starting 99), and extracts the chapter.

Standard library only. Any tax/rate figures are clearly illustrative, not advice; verify current law before use.
"""
def validate_hsn(code):
    code = str(code).strip()
    is_sac = code.startswith("99") and len(code) == 6
    valid = code.isdigit() and (len(code) in (4,6,8) or is_sac) and code[:2] != "00"
    return {"code": code, "valid": valid, "kind": "SAC" if is_sac else "HSN",
            "chapter": code[:2] if valid else None, "digits": len(code)}
