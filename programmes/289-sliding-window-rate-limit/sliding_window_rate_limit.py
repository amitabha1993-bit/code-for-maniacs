"""Sliding Window Rate Limiter. Per-key sliding-window limiter with retry-after calculation."""
from collections import defaultdict,deque
class SlidingWindowLimiter:
    def __init__(self,limit,window_seconds):
        self.limit=limit; self.window=window_seconds; self._hits=defaultdict(deque)
    def _prune(self,key,now):
        hits=self._hits[key]
        while hits and hits[0]<=now-self.window: hits.popleft()
        return hits
    def allow(self,key,now):
        hits=self._prune(key,now)
        if len(hits)>=self.limit: return False
        hits.append(now); return True
    def retry_after(self,key,now):
        hits=self._prune(key,now)
        if len(hits)<self.limit: return 0
        return max(0,hits[0]+self.window-now)
    def remaining(self,key,now):
        return max(0,self.limit-len(self._prune(key,now)))
