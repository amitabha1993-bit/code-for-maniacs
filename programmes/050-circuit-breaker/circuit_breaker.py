"""Circuit breaker: stop calling a failing service for a while."""
import time
class CircuitBreaker:
    def __init__(self,fail_max=3,reset_after=30):
        self.fail_max=fail_max; self.reset_after=reset_after; self.fails=0; self.opened_at=None
    def call(self,fn,*a,**k):
        if self.opened_at and time.time()-self.opened_at<self.reset_after:
            raise RuntimeError("circuit open")
        try:
            out=fn(*a,**k); self.fails=0; self.opened_at=None; return out
        except Exception:
            self.fails+=1
            if self.fails>=self.fail_max: self.opened_at=time.time()
            raise
