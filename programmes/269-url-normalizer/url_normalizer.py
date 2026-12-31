"""URL Normalizer. Canonicalise URLs: scheme/host case, default ports, dot segments, sorted query."""
from urllib.parse import urlsplit,urlunsplit,parse_qsl,urlencode
DEFAULT_PORTS={"http":80,"https":443,"ws":80,"wss":443}
def _clean_path(path):
    out=[]
    for seg in path.split("/"):
        if seg in ("","."): continue
        if seg=="..":
            if out: out.pop()
        else: out.append(seg)
    cleaned="/"+"/".join(out)
    if path.endswith("/") and not cleaned.endswith("/"): cleaned+="/"
    return cleaned
def normalize(url,sort_query=True,strip_fragment=True):
    parts=urlsplit(url.strip())
    scheme=(parts.scheme or "https").lower(); host=(parts.hostname or "").lower()
    if not host: raise ValueError("url needs a host")
    port=parts.port
    netloc=host
    if parts.username: netloc=parts.username+("@"+netloc)
    if port and DEFAULT_PORTS.get(scheme)!=port: netloc+=f":{port}"
    query=parts.query
    if sort_query and query: query=urlencode(sorted(parse_qsl(query,keep_blank_values=True)))
    return urlunsplit((scheme,netloc,_clean_path(parts.path or "/"),query,"" if strip_fragment else parts.fragment))
