"""Signed Expiring URLs. HMAC-signed download URLs that expire and reject tampering."""
import hashlib,hmac
from urllib.parse import urlsplit,parse_qsl,urlencode,urlunsplit
def _signature(secret,path,expires):
    return hmac.new(secret.encode(),f"{path}:{expires}".encode(),hashlib.sha256).hexdigest()
def sign_url(secret,url,now,ttl=3600):
    parts=urlsplit(url); expires=int(now+ttl)
    query=dict(parse_qsl(parts.query)); query["expires"]=str(expires)
    query["signature"]=_signature(secret,parts.path,expires)
    return urlunsplit((parts.scheme,parts.netloc,parts.path,urlencode(query),parts.fragment))
def verify_url(secret,url,now):
    parts=urlsplit(url); query=dict(parse_qsl(parts.query))
    try: expires=int(query["expires"]); signature=query["signature"]
    except (KeyError,ValueError): return False,"missing signature"
    if now>expires: return False,"expired"
    if not hmac.compare_digest(_signature(secret,parts.path,expires),signature):
        return False,"bad signature"
    return True,"ok"
