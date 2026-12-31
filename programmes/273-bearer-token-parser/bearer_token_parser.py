"""Bearer Token Parser. Strict Authorization: Bearer parsing with token charset and length rules."""
import re
TOKEN_RE=re.compile(r"^[A-Za-z0-9\-._~+/]+=*$")
def parse_bearer(header,min_length=8):
    if not header: raise ValueError("missing Authorization header")
    parts=header.strip().split(None,1)
    if len(parts)!=2 or parts[0].lower()!="bearer": raise ValueError("expected Bearer scheme")
    token=parts[1].strip()
    if len(token)<min_length: raise ValueError("token too short")
    if not TOKEN_RE.match(token): raise ValueError("token has invalid characters")
    return token
def build_bearer(token): return f"Bearer {parse_bearer('Bearer '+token,min_length=1)}"
def redact_bearer(header):
    try: token=parse_bearer(header,min_length=1)
    except ValueError: return "<invalid>"
    return f"Bearer {token[:4]}...{token[-2:]}" if len(token)>8 else "Bearer ***"
