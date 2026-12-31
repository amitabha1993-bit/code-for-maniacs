"""Mini FastAPI-Style Router. Method routing with {param} path segments, 404 and 405 handling, in pure stdlib."""
class Router:
    def __init__(self): self.routes=[]
    def add(self,method,pattern,handler):
        if not pattern.startswith("/"): raise ValueError("pattern must start with /")
        self.routes.append((method.upper(),[s for s in pattern.split("/") if s],handler)); return handler
    def route(self,method,pattern):
        def deco(fn): self.add(method,pattern,fn); return fn
        return deco
    def dispatch(self,method,path):
        parts=[s for s in path.split("/") if s]; allowed=[]
        for meth,segs,handler in self.routes:
            if len(segs)!=len(parts): continue
            params={}; ok=True
            for seg,part in zip(segs,parts):
                if seg.startswith("{") and seg.endswith("}"): params[seg[1:-1]]=part
                elif seg!=part: ok=False; break
            if not ok: continue
            if meth!=method.upper(): allowed.append(meth); continue
            return 200,handler(**params)
        if allowed: return 405,{"error":"method_not_allowed","allow":sorted(set(allowed))}
        return 404,{"error":"not_found","path":path}
