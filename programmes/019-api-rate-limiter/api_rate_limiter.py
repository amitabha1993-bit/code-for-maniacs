"""API Rate Limiter - original, stdlib only."""
class RateLimiter:
 def __init__(self,limit): self.limit=limit;self.count=0
 def allow(self):
  self.count+=1;return self.count<=self.limit

if __name__=="__main__":
    print("API Rate Limiter ready")
