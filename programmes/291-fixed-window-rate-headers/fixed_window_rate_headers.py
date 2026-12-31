"""Fixed Window Rate Limit Headers. Fixed-window counting that emits X-RateLimit-* and Retry-After headers."""
class FixedWindowLimiter:
    def __init__(self,limit,window_seconds):
        self.limit=limit; self.window=window_seconds; self._counts={}
    def check(self,key,now):
        window_start=int(now//self.window)*self.window
        bucket=(key,window_start); count=self._counts.get(bucket,0)+1
        self._counts[bucket]=count
        allowed=count<=self.limit
        headers={"X-RateLimit-Limit":str(self.limit),
                 "X-RateLimit-Remaining":str(max(0,self.limit-count)),
                 "X-RateLimit-Reset":str(window_start+self.window)}
        if not allowed: headers["Retry-After"]=str(window_start+self.window-int(now))
        return allowed,headers
