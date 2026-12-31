"""Content-Security-Policy Builder. Build and parse CSP headers; flag unsafe-inline and wildcard sources."""
def build_csp(directives):
    parts=[]
    for name,sources in directives.items():
        if isinstance(sources,str): sources=[sources]
        parts.append(name+(" "+" ".join(sources) if sources else ""))
    return "; ".join(parts)
def parse_csp(header):
    directives={}
    for part in (header or "").split(";"):
        tokens=part.strip().split()
        if tokens: directives[tokens[0]]=tokens[1:]
    return directives
def audit_csp(header):
    directives=parse_csp(header); warnings=[]
    if "default-src" not in directives: warnings.append("missing default-src")
    for name,sources in directives.items():
        if "'unsafe-inline'" in sources: warnings.append(f"{name} allows unsafe-inline")
        if "'unsafe-eval'" in sources: warnings.append(f"{name} allows unsafe-eval")
        if "*" in sources: warnings.append(f"{name} allows any origin (*)")
    if "object-src" not in directives: warnings.append("missing object-src")
    if "frame-ancestors" not in directives: warnings.append("missing frame-ancestors")
    return warnings
STRICT={"default-src":["'self'"],"object-src":["'none'"],"frame-ancestors":["'none'"],"base-uri":["'self'"]}
