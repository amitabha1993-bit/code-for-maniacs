"""SSRF URL Guard. Block URLs pointing at private, loopback, link-local or metadata addresses."""
import ipaddress
from urllib.parse import urlsplit
BLOCKED_HOSTS={"localhost","metadata.google.internal"}
def check_url(url,allowed_schemes=("http","https"),allowed_ports=(80,443)):
    parts=urlsplit(url or "")
    if parts.scheme not in allowed_schemes: return False,f"scheme {parts.scheme!r} not allowed"
    host=(parts.hostname or "").lower()
    if not host: return False,"missing host"
    if host in BLOCKED_HOSTS or host.endswith(".local") or host.endswith(".internal"):
        return False,"internal hostname"
    try:
        address=ipaddress.ip_address(host)
    except ValueError:
        address=None
    if address is not None:
        if address.is_private or address.is_loopback or address.is_link_local or address.is_reserved or address.is_multicast:
            return False,f"non-public IP {host}"
    if parts.port and parts.port not in allowed_ports:
        return False,f"port {parts.port} not allowed"
    if parts.username or parts.password: return False,"credentials in URL"
    return True,"ok"
def is_safe_url(url,**kwargs): return check_url(url,**kwargs)[0]
