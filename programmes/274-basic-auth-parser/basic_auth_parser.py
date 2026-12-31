"""HTTP Basic Auth Parser. Build and parse Basic credentials, allowing colons inside the password."""
import base64
def build_basic(username,password):
    if ":" in username: raise ValueError("username cannot contain ':'")
    raw=f"{username}:{password}".encode()
    return "Basic "+base64.b64encode(raw).decode()
def parse_basic(header):
    if not header: raise ValueError("missing Authorization header")
    parts=header.strip().split(None,1)
    if len(parts)!=2 or parts[0].lower()!="basic": raise ValueError("expected Basic scheme")
    try: decoded=base64.b64decode(parts[1],validate=True).decode()
    except Exception as exc: raise ValueError("invalid base64 credentials") from exc
    if ":" not in decoded: raise ValueError("credentials missing ':'")
    username,password=decoded.split(":",1)
    if not username: raise ValueError("empty username")
    return username,password
def check_basic(header,expected_user,expected_password):
    import hmac
    try: user,password=parse_basic(header)
    except ValueError: return False
    return hmac.compare_digest(user,expected_user) and hmac.compare_digest(password,expected_password)
