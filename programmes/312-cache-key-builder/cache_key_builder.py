"""Cache Key Builder. Stable cache keys from method, URL, sorted query and Vary headers."""
import hashlib
from urllib.parse import urlsplit,parse_qsl,urlencode
def build_key(method,url,headers=None,vary=(),body=None,hash_long=True):
    parts=urlsplit(url)
    query=urlencode(sorted(parse_qsl(parts.query,keep_blank_values=True)))
    canonical=f"{parts.scheme.lower()}://{(parts.hostname or '').lower()}{parts.path}"
    if query: canonical+="?"+query
    pieces=[method.upper(),canonical]
    lowered={k.lower():v.strip() for k,v in (headers or {}).items()}
    for name in vary: pieces.append(f"{name.lower()}={lowered.get(name.lower(),'').lower()}")
    if body:
        data=body.encode() if isinstance(body,str) else body
        pieces.append("body="+hashlib.sha256(data).hexdigest()[:16])
    key="|".join(pieces)
    if hash_long and len(key)>120:
        return "sha256:"+hashlib.sha256(key.encode()).hexdigest()
    return key
