"""Secret Redactor for Logs. Recursively redact sensitive dict keys and token patterns before logging."""
import re
SENSITIVE=("password","passwd","secret","token","api_key","apikey","authorization","cookie","private")
PATTERNS=[re.compile(r"(Bearer\s+)[A-Za-z0-9\-._~+/]+=*",re.I),
          re.compile(r"((?:password|api[_-]?key|secret|token)\s*[=:]\s*)[^\s&,;]+",re.I)]
def redact_text(text):
    out=str(text)
    for pattern in PATTERNS: out=pattern.sub(r"\1***",out)
    return out
def redact(obj):
    if isinstance(obj,dict):
        return {k:("***" if any(s in k.lower() for s in SENSITIVE) else redact(v)) for k,v in obj.items()}
    if isinstance(obj,(list,tuple)): return [redact(v) for v in obj]
    if isinstance(obj,str): return redact_text(obj)
    return obj
