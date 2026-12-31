"""API Version Negotiator. Resolve API version from path, header or Accept media type against supported versions."""
import re
def extract(path=None,header=None,accept=None):
    if path:
        found=re.match(r"^/v(\d+)(?:/|$)",path)
        if found: return int(found.group(1)),"path"
    if header:
        found=re.search(r"(\d+)",str(header))
        if found: return int(found.group(1)),"header"
    if accept:
        found=re.search(r"vnd\.[^;]*?\.v(\d+)",accept)
        if found: return int(found.group(1)),"accept"
    return None,None
def negotiate(supported,path=None,header=None,accept=None,default=None):
    requested,source=extract(path,header,accept)
    supported=sorted(supported)
    if requested is None:
        chosen=default if default is not None else supported[-1]
        return {"version":chosen,"source":"default","requested":None}
    if requested in supported: return {"version":requested,"source":source,"requested":requested}
    lower=[v for v in supported if v<requested]
    if lower: return {"version":lower[-1],"source":source,"requested":requested,"downgraded":True}
    raise ValueError(f"unsupported API version {requested}; supported {supported}")
