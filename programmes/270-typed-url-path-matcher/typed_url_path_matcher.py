"""Typed URL Path Matcher. Match /users/{id:int} style patterns with typed converters and a trailing wildcard."""
import re
CONVERTERS={"int":(r"-?\d+",int),"slug":(r"[a-z0-9-]+",str),"str":(r"[^/]+",str),"float":(r"-?\d+(?:\.\d+)?",float)}
def compile_pattern(pattern):
    names=[]; regex=""
    for seg in [s for s in pattern.split("/") if s]:
        if seg=="*": regex+=r"(?:/(?P<wildcard>.*))?"; names.append(("wildcard",str))
        elif seg.startswith("{") and seg.endswith("}"):
            inner=seg[1:-1]; name,_,typ=inner.partition(":"); typ=typ or "str"
            if typ not in CONVERTERS: raise ValueError(f"unknown converter {typ}")
            pat,conv=CONVERTERS[typ]; regex+=f"/(?P<{name}>{pat})"; names.append((name,conv))
        else: regex+="/"+re.escape(seg)
    return re.compile("^"+(regex or "/")+"$"),names
def match(pattern,path):
    regex,names=compile_pattern(pattern); found=regex.match(path)
    if not found: return None
    return {name:(conv(found.group(name)) if found.group(name) is not None else None) for name,conv in names}
