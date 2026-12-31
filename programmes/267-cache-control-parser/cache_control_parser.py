"""Cache-Control Parser. Parse Cache-Control directives and decide freshness for shared/private caches."""
def parse_cache_control(header):
    directives={}
    for part in (header or "").split(","):
        part=part.strip().lower()
        if not part: continue
        if "=" in part:
            k,v=part.split("=",1); directives[k.strip()]=v.strip().strip('"')
        else: directives[part]=True
    return directives
def freshness(header,age_seconds,shared=False):
    d=parse_cache_control(header)
    if "no-store" in d: return {"storable":False,"fresh":False,"reason":"no-store"}
    if shared and "private" in d: return {"storable":False,"fresh":False,"reason":"private"}
    if "no-cache" in d: return {"storable":True,"fresh":False,"reason":"no-cache revalidate"}
    limit=None
    if shared and "s-maxage" in d: limit=int(d["s-maxage"])
    elif "max-age" in d: limit=int(d["max-age"])
    if limit is None: return {"storable":True,"fresh":False,"reason":"no freshness lifetime"}
    return {"storable":True,"fresh":age_seconds<limit,"reason":f"age {age_seconds} vs {limit}","remaining":max(0,limit-age_seconds)}
