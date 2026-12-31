"""Cookie Parser and Builder. Parse Cookie headers and build safe Set-Cookie values with SameSite/Secure/HttpOnly checks."""
def parse_cookies(header):
    cookies={}
    for part in (header or "").split(";"):
        part=part.strip()
        if not part: continue
        if "=" in part:
            name,value=part.split("=",1); cookies[name.strip()]=value.strip().strip('"')
        else: cookies[part]=""
    return cookies
def build_cookie(name,value,max_age=None,path="/",secure=True,http_only=True,same_site="Lax"):
    if same_site not in ("Lax","Strict","None"): raise ValueError("bad SameSite")
    if same_site=="None" and not secure: raise ValueError("SameSite=None requires Secure")
    if any(c in name for c in " ;=") or ";" in value: raise ValueError("invalid cookie name/value")
    parts=[f"{name}={value}",f"Path={path}",f"SameSite={same_site}"]
    if max_age is not None: parts.append(f"Max-Age={int(max_age)}")
    if secure: parts.append("Secure")
    if http_only: parts.append("HttpOnly")
    return "; ".join(parts)
