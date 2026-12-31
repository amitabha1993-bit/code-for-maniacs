"""Cache Stampede Single-Flight. Only one caller recomputes a hot key; others wait for the leader result."""
class SingleFlight:
    def __init__(self): self._cache={}; self._inflight=set(); self.computations=0
    def begin(self,key):
        if key in self._cache: return "cached",self._cache[key]
        if key in self._inflight: return "wait",None
        self._inflight.add(key); return "leader",None
    def complete(self,key,value):
        self._cache[key]=value; self._inflight.discard(key); return value
    def fail(self,key): self._inflight.discard(key)
    def get_or_compute(self,key,compute):
        status,value=self.begin(key)
        if status=="cached": return value
        if status=="wait": raise RuntimeError("computation already in flight; retry shortly")
        try:
            self.computations+=1; return self.complete(key,compute())
        except Exception:
            self.fail(key); raise
    def invalidate(self,key): self._cache.pop(key,None)
