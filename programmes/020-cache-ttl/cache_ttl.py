"""TTL Cache - original, stdlib only."""
import time
class TTLCache:
 def __init__(self,ttl=60): self.ttl=ttl;self.d={}
 def set(self,k,v): self.d[k]=(time.time(),v)
 def get(self,k):
  t,v=self.d.get(k,(0,None));return v if time.time()-t<self.ttl else None

if __name__=="__main__":
    print("TTL Cache ready")
