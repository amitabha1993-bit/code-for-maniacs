"""Security Headers Builder. Sensible security response headers with overrides and CRLF-injection checks."""
DEFAULTS={
 "X-Content-Type-Options":"nosniff",
 "X-Frame-Options":"DENY",
 "Referrer-Policy":"strict-origin-when-cross-origin",
 "Permissions-Policy":"camera=(), microphone=(), geolocation=()",
 "Cross-Origin-Opener-Policy":"same-origin",
}
def build_headers(overrides=None,remove=(),hsts_max_age=31536000):
    headers=dict(DEFAULTS)
    if hsts_max_age: headers["Strict-Transport-Security"]=f"max-age={int(hsts_max_age)}; includeSubDomains"
    for name in remove: headers.pop(name,None)
    for name,value in (overrides or {}).items():
        if any(c in name for c in "\r\n:") or any(c in str(value) for c in "\r\n"):
            raise ValueError("header injection attempt")
        if value is None: headers.pop(name,None)
        else: headers[name]=str(value)
    return headers
def missing_headers(headers):
    lowered={k.lower() for k in headers}
    required=["x-content-type-options","x-frame-options","strict-transport-security","referrer-policy"]
    return [name for name in required if name not in lowered]
