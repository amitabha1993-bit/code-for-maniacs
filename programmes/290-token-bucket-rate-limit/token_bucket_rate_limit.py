"""Token Bucket Rate Limiter. Token bucket with burst capacity, steady refill and multi-token costs."""
class TokenBucket:
    def __init__(self,capacity,refill_per_second):
        if capacity<1 or refill_per_second<=0: raise ValueError("bad bucket config")
        self.capacity=float(capacity); self.rate=float(refill_per_second); self._state={}
    def _tokens(self,key,now):
        tokens,last=self._state.get(key,(self.capacity,now))
        tokens=min(self.capacity,tokens+max(0,now-last)*self.rate)
        self._state[key]=(tokens,now); return tokens
    def allow(self,key,now,cost=1):
        tokens=self._tokens(key,now)
        if tokens<cost: return False
        self._state[key]=(tokens-cost,now); return True
    def available(self,key,now): return self._tokens(key,now)
    def wait_seconds(self,key,now,cost=1):
        tokens=self._tokens(key,now)
        return 0 if tokens>=cost else (cost-tokens)/self.rate
