"""Create and verify HS256 JWTs with stdlib only."""
import base64,hashlib,hmac,json,time
def _b64(d): return base64.urlsafe_b64encode(d).rstrip(b"=").decode()
def _unb64(s): return base64.urlsafe_b64decode(s+"="*(-len(s)%4))
def create(secret,payload,ttl=3600):
    head=_b64(json.dumps({"alg":"HS256","typ":"JWT"}).encode())
    body=_b64(json.dumps({**payload,"exp":int(time.time())+ttl}).encode())
    sig=_b64(hmac.new(secret.encode(),f"{head}.{body}".encode(),hashlib.sha256).digest())
    return f"{head}.{body}.{sig}"
def verify(secret,token):
    head,body,sig=token.split(".")
    good=_b64(hmac.new(secret.encode(),f"{head}.{body}".encode(),hashlib.sha256).digest())
    if not hmac.compare_digest(good,sig): raise ValueError("bad signature")
    data=json.loads(_unb64(body))
    if data["exp"]<time.time(): raise ValueError("expired")
    return data
