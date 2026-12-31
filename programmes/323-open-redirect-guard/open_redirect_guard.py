"""Open Redirect Guard. Validate post-login redirect targets: relative or allowlisted hosts only."""
from urllib.parse import urlsplit
def safe_redirect(target,allowed_hosts=(),default="/"):
    if not target: return default
    cleaned=str(target).strip()
    if cleaned.startswith("//") or "\\" in cleaned: return default
    parts=urlsplit(cleaned)
    if parts.scheme and parts.scheme not in ("http","https"): return default
    if parts.netloc:
        host=(parts.hostname or "").lower()
        if host not in {h.lower() for h in allowed_hosts}: return default
        return cleaned
    if not cleaned.startswith("/"): return default
    return cleaned
def is_safe_redirect(target,**kwargs):
    return safe_redirect(target,default=None,**kwargs) is not None
