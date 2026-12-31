"""HSTS Policy Checker. Parse Strict-Transport-Security and check preload eligibility rules."""
def parse_hsts(header):
    result={"max_age":None,"include_subdomains":False,"preload":False}
    for part in (header or "").split(";"):
        part=part.strip().lower()
        if part.startswith("max-age="):
            try: result["max_age"]=int(part.split("=",1)[1])
            except ValueError: result["max_age"]=None
        elif part=="includesubdomains": result["include_subdomains"]=True
        elif part=="preload": result["preload"]=True
    return result
def audit_hsts(header):
    policy=parse_hsts(header); issues=[]
    if policy["max_age"] is None: issues.append("missing max-age")
    elif policy["max_age"]<31536000: issues.append("max-age under one year")
    if not policy["include_subdomains"]: issues.append("missing includeSubDomains")
    preload_ready=not issues and policy["preload"]
    return {"policy":policy,"issues":issues,"preload_ready":preload_ready}
