"""Bulkhead Concurrency Limiter. Global plus per-tenant concurrency caps so one tenant cannot starve others."""
from contextlib import contextmanager
class BulkheadFull(Exception): pass
class Bulkhead:
    def __init__(self,global_limit,per_tenant_limit):
        self.global_limit=global_limit; self.per_tenant=per_tenant_limit
        self.active=0; self.by_tenant={}; self.rejected=0
    def acquire(self,tenant):
        if self.active>=self.global_limit or self.by_tenant.get(tenant,0)>=self.per_tenant:
            self.rejected+=1; return False
        self.active+=1; self.by_tenant[tenant]=self.by_tenant.get(tenant,0)+1; return True
    def release(self,tenant):
        if self.by_tenant.get(tenant,0)<=0: raise ValueError("release without acquire")
        self.active-=1; self.by_tenant[tenant]-=1
    @contextmanager
    def slot(self,tenant):
        if not self.acquire(tenant): raise BulkheadFull(tenant)
        try: yield
        finally: self.release(tenant)
    def stats(self): return {"active":self.active,"by_tenant":dict(self.by_tenant),"rejected":self.rejected}
