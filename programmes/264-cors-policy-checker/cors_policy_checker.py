"""CORS Policy Checker. Origin allowlists (exact + subdomain wildcard), preflight checks and response headers."""
def origin_allowed(origin,allowed):
    if not origin: return False
    for rule in allowed:
        if rule=="*": return True
        if rule.startswith("*."):
            suffix=rule[1:]  # .example.com
            host=origin.split("://",1)[-1].split("/")[0].split(":")[0]
            if host.endswith(suffix) and host!=suffix[1:]: return True
        elif origin==rule: return True
    return False
def check_preflight(origin,method,request_headers,allowed_origins,allowed_methods,allowed_headers):
    if not origin_allowed(origin,allowed_origins): return False,"origin not allowed"
    if method.upper() not in [x.upper() for x in allowed_methods]: return False,"method not allowed"
    wanted={h.strip().lower() for h in (request_headers or "").split(",") if h.strip()}
    if not wanted.issubset({h.lower() for h in allowed_headers}): return False,"header not allowed"
    return True,"ok"
def cors_headers(origin,allowed_origins,allow_credentials=False):
    if not origin_allowed(origin,allowed_origins): return {}
    headers={"Access-Control-Allow-Origin":origin if allow_credentials else ("*" if "*" in allowed_origins else origin),"Vary":"Origin"}
    if allow_credentials: headers["Access-Control-Allow-Credentials"]="true"
    return headers
