"""Signed Session Cookie. HMAC-signed, timestamped session values; tamper and expiry are rejected."""
import base64,hashlib,hmac,json
def _b64(data): return base64.urlsafe_b64encode(data).decode().rstrip("=")
def _unb64(text): return base64.urlsafe_b64decode(text+"="*(-len(text)%4))
def sign_session(secret,data,now):
    payload=_b64(json.dumps({"data":data,"iat":now},separators=(",",":"),sort_keys=True).encode())
    sig=_b64(hmac.new(secret.encode(),payload.encode(),hashlib.sha256).digest())
    return f"{payload}.{sig}"
def verify_session(secret,cookie,now,max_age=3600):
    try: payload,sig=cookie.split(".",1)
    except (ValueError,AttributeError) as exc: raise ValueError("malformed cookie") from exc
    expected=_b64(hmac.new(secret.encode(),payload.encode(),hashlib.sha256).digest())
    if not hmac.compare_digest(expected,sig): raise ValueError("bad signature")
    body=json.loads(_unb64(payload))
    if now-body["iat"]>max_age: raise ValueError("session expired")
    if body["iat"]>now+60: raise ValueError("session from future")
    return body["data"]
