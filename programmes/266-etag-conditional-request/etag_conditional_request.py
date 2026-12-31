"""ETag and Conditional Requests. Strong/weak ETags from content hashes and If-None-Match / If-Match evaluation."""
import hashlib
def make_etag(data,weak=False):
    if isinstance(data,str): data=data.encode()
    tag=hashlib.sha256(data).hexdigest()[:32]
    return f'W/"{tag}"' if weak else f'"{tag}"'
def _split(value):
    return [v.strip() for v in (value or "").split(",") if v.strip()]
def if_none_match(etag,header):
    tags=_split(header)
    if "*" in tags: return True
    strip=lambda t:t[2:] if t.startswith("W/") else t
    return any(strip(t)==strip(etag) for t in tags)
def if_match(etag,header):
    if header is None: return True
    tags=_split(header)
    if "*" in tags: return True
    return etag in tags  # strong comparison only
def conditional_status(etag,method,if_none=None,if_match_header=None):
    if not if_match(etag,if_match_header): return 412
    if if_none and if_none_match(etag,if_none):
        return 304 if method.upper() in ("GET","HEAD") else 412
    return 200
